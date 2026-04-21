"""
Main Flask application for Resume Generator
"""
import os
import json
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
from datetime import datetime

from modules.resume_parser import ResumeParser
from modules.job_analyzer import JobAnalyzer
from modules.matcher import ResumeMatcher
from modules.resume_generator import ResumeGenerator
from modules.ats_optimizer import ATSOptimizer
from config import config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(config['development'])

# Enable CORS
CORS(app)

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize modules
resume_parser = ResumeParser()
job_analyzer = JobAnalyzer()
matcher = ResumeMatcher()
ats_optimizer = ATSOptimizer()

# Store uploaded resume paths in memory (consider using database for production)
user_sessions = {}


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Resume Generator API is running'}), 200


@app.route('/api/upload-base-resume', methods=['POST'])
def upload_base_resume():
    """
    Upload and parse a base resume
    """
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check file extension
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file format. Allowed: PDF, DOCX, TXT'}), 400
        
        # Save the file
        filename = secure_filename(f"base_resume_{datetime.now().timestamp()}")
        file_extension = file.filename.rsplit('.', 1)[1].lower()
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{filename}.{file_extension}")
        
        file.save(filepath)
        
        # Parse the resume
        resume_data = resume_parser.parse_file(filepath)
        
        # Store in session
        session_id = str(datetime.now().timestamp())
        user_sessions[session_id] = {
            'base_resume_path': filepath,
            'parsed_resume': resume_data,
            'timestamp': datetime.now().isoformat()
        }
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'resume_data': {
                'skills': resume_data.get('skills', []),
                'experience_count': len(resume_data.get('experience', [])),
                'education': resume_data.get('education', []),
                'contact': resume_data.get('contact', [])
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/analyze-job-description', methods=['POST'])
def analyze_job():
    """
    Analyze a job description
    """
    try:
        data = request.get_json()
        
        if not data or 'job_description' not in data:
            return jsonify({'error': 'Job description is required'}), 400
        
        session_id = data.get('session_id')
        if not session_id or session_id not in user_sessions:
            return jsonify({'error': 'Invalid session. Please upload a resume first.'}), 400
        
        job_description = data['job_description']
        
        # Analyze the job description
        job_data = job_analyzer.analyze_job_description(job_description)
        
        # Calculate match score
        parsed_resume = user_sessions[session_id]['parsed_resume']
        match_result = matcher.calculate_match_score(parsed_resume, job_data)
        
        # Calculate ATS score for the job
        ats_result = ats_optimizer.optimize(
            parsed_resume.get('raw_text', ''),
            job_description
        )
        
        # Store job analysis in session
        user_sessions[session_id]['job_data'] = job_data
        user_sessions[session_id]['match_result'] = match_result
        user_sessions[session_id]['ats_result'] = ats_result
        user_sessions[session_id]['last_job_description'] = job_description
        
        return jsonify({
            'success': True,
            'match_score': {
                'overall': match_result['overall_score'],
                'skills': match_result['skills_match'],
                'experience': match_result['experience_match'],
                'technical': match_result['technical_match'],
                'education': match_result['education_match'],
                'soft_skills': match_result['soft_skills_match']
            },
            'matched_skills': match_result['matched_skills'][:10],
            'missing_skills': match_result['missing_skills'][:10],
            'ats_score': ats_result['ats_score'],
            'ats_improvements': [s for s in ats_result['suggestions'][:5]],
            'job_analysis': {
                'skills_required': job_data.get('skills', [])[:10],
                'key_technologies': job_data.get('key_technologies', []),
                'seniority': job_data.get('seniority', ''),
                'experience_level': job_data.get('experience_level', '')
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-tailored-resume', methods=['POST'])
def generate_tailored_resume():
    """
    Generate a tailored resume based on job description
    """
    try:
        data = request.get_json()
        session_id = data.get('session_id')
        
        if not session_id or session_id not in user_sessions:
            return jsonify({'error': 'Invalid session'}), 400
        
        session = user_sessions[session_id]
        
        if 'job_data' not in session:
            return jsonify({'error': 'Please analyze a job description first'}), 400
        
        # Generate tailored resume
        output_filename = f"tailored_resume_{datetime.now().timestamp()}.docx"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        generator = ResumeGenerator(session['base_resume_path'])
        generated_path = generator.generate_tailored_resume(
            session['parsed_resume'],
            session['job_data'],
            output_path
        )
        
        # Store the generated resume info
        if 'generated_resumes' not in session:
            session['generated_resumes'] = []
        
        session['generated_resumes'].append({
            'path': generated_path,
            'timestamp': datetime.now().isoformat(),
            'filename': output_filename,
            'match_score': session.get('match_result', {}).get('overall_score', 0),
            'ats_score': session.get('ats_result', {}).get('ats_score', 0)
        })
        
        return jsonify({
            'success': True,
            'message': 'Resume generated successfully',
            'download_path': f'/api/download-resume/{session_id}/{output_filename}',
            'ats_score': session['ats_result']['ats_score'],
            'optimization_suggestions': ats_optimizer.generate_optimization_suggestions(
                session['parsed_resume'],
                session['job_data'],
                session['ats_result']
            )
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/download-resume/<session_id>/<filename>', methods=['GET'])
def download_resume(session_id, filename):
    """
    Download a generated resume
    """
    try:
        if session_id not in user_sessions:
            return jsonify({'error': 'Invalid session'}), 400
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(
            filepath,
            as_attachment=True,
            download_name=f"tailored_resume_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/get-session-history/<session_id>', methods=['GET'])
def get_session_history(session_id):
    """
    Get history of resumes generated in a session
    """
    try:
        if session_id not in user_sessions:
            return jsonify({'error': 'Invalid session'}), 400
        
        session = user_sessions[session_id]
        
        return jsonify({
            'success': True,
            'session_id': session_id,
            'created_at': session.get('timestamp'),
            'resume_summary': {
                'skills_count': len(session['parsed_resume'].get('skills', [])),
                'experience_count': len(session['parsed_resume'].get('experience', [])),
                'education': session['parsed_resume'].get('education', [])
            },
            'generated_resumes': session.get('generated_resumes', []),
            'last_match_score': session.get('match_result', {}).get('overall_score', 0) if 'match_result' in session else None
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/get-ats-optimization-tips', methods=['POST'])
def get_ats_tips():
    """
    Get ATS optimization tips for a session
    """
    try:
        data = request.get_json()
        session_id = data.get('session_id')
        
        if not session_id or session_id not in user_sessions:
            return jsonify({'error': 'Invalid session'}), 400
        
        session = user_sessions[session_id]
        
        if 'ats_result' not in session:
            return jsonify({'error': 'Please analyze a job description first'}), 400
        
        return jsonify({
            'success': True,
            'ats_score': session['ats_result']['ats_score'],
            'score_breakdown': session['ats_result'].get('rating_details', {}),
            'all_suggestions': session['ats_result'].get('suggestions', []),
            'missing_keywords': session['ats_result'].get('missing_keywords', []),
            'matched_keywords': session['ats_result'].get('matched_keywords', [])
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
