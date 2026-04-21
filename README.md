# Resume Generator - ATS-Optimized Resume Tailoring

A comprehensive application that generates resumes tailored to specific job descriptions while maintaining formatting and optimizing for Applicant Tracking Systems (ATS).

## 🎯 Features

### Core Functionality
- **Resume Upload & Parsing**: Upload your base resume (PDF, DOCX, or TXT)
- **Job Description Analysis**: Submit any job description for detailed analysis
- **Match Scoring**: Get a comprehensive job match score (0-100%) with breakdowns:
  - Skills Match: How well your skills align
  - Experience Match: Relevance of your work history
  - Technical Match: Compatibility with required technologies
  - Education Match: Educational background alignment
  - Soft Skills Match: Interpersonal skills match

### Resume Generation
- **Tailored Resumes**: Generate custom resumes optimized for specific jobs
- **Format Preservation**: Maintains the original resume structure, fonts, and formatting
- **Content Optimization**: Intelligently highlights relevant experience and skills
- **Action Verb Enhancement**: Upgrades weak verbs with stronger alternatives

### ATS Optimization
- **ATS Score Calculation**: Get a detailed ATS compatibility score
- **Formatting Analysis**: Identifies formatting issues that confuse ATS systems
- **Keyword Optimization**: Suggests missing critical keywords
- **Best Practices**: Provides actionable recommendations for improvement

### Additional Features
- **Session Management**: Access your resume and generated versions anytime
- **Multiple Resumes**: Generate and compare multiple tailored versions
- **Detailed Analytics**: View comprehensive match analysis and breakdowns
- **Download Management**: Easy access to all generated resumes

## 🏗️ Architecture

### Backend (Flask)
```
backend/
├── app.py                 # Main Flask application
├── config.py             # Configuration management
├── requirements.txt      # Python dependencies
├── modules/
│   ├── resume_parser.py    # Resume text extraction and parsing
│   ├── job_analyzer.py     # Job description analysis
│   ├── matcher.py          # Resume-to-job matching algorithm
│   ├── resume_generator.py # Tailored resume generation
│   └── ats_optimizer.py    # ATS score calculation and optimization
└── uploads/              # Temporary file storage
```

### Frontend (React + Vite)
```
frontend/
├── src/
│   ├── App.jsx                    # Main application component
│   ├── App.css                    # Global styles
│   ├── main.jsx                   # Entry point
│   └── components/
│       ├── ResumeUpload/          # Resume upload interface
│       ├── JobDescriptionInput/   # Job description input
│       ├── MatchScoreDisplay/     # Match score visualization
│       ├── ATSScoreCard/          # ATS score display
│       └── GeneratedResumesHistory/ # Resume management
├── package.json
├── vite.config.js
└── index.html
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Create a Python virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download NLTK data (optional, for better NLP):**
   ```python
   python -m nltk.downloader punkt stopwords
   ```

4. **Create a `.env` file:**
   ```bash
   cp .env.example .env
   ```

5. **Run the backend:**
   ```bash
   python app.py
   ```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Run the development server:**
   ```bash
   npm run dev
   ```

The application will be available at `http://localhost:3000`

### Access the Application

Open your browser and navigate to `http://localhost:3000`

## 📋 API Endpoints

### POST `/api/upload-base-resume`
Upload and parse a base resume.

**Request:**
```
multipart/form-data with file field
```

**Response:**
```json
{
  "success": true,
  "session_id": "session123",
  "resume_data": {
    "skills": ["Python", "JavaScript", ...],
    "experience_count": 3,
    "education": [...],
    "contact": [...]
  }
}
```

### POST `/api/analyze-job-description`
Analyze a job description and calculate match score.

**Request:**
```json
{
  "session_id": "session123",
  "job_description": "..."
}
```

**Response:**
```json
{
  "success": true,
  "match_score": {
    "overall": 78.5,
    "skills": 85.0,
    "experience": 75.0,
    ...
  },
  "ats_score": 82,
  "matched_skills": [...],
  "missing_skills": [...]
}
```

### POST `/api/generate-tailored-resume`
Generate a resume tailored to the analyzed job description.

**Request:**
```json
{
  "session_id": "session123"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Resume generated successfully",
  "download_path": "/api/download-resume/session123/filename.docx",
  "ats_score": 85
}
```

### GET `/api/download-resume/<session_id>/<filename>`
Download a generated resume.

### GET `/api/get-session-history/<session_id>`
Get the history of resumes generated in a session.

### POST `/api/get-ats-optimization-tips`
Get detailed ATS optimization suggestions.

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
FLASK_ENV=development
OPENAI_API_KEY=your_key_here
DEBUG=True
```

### Flask Configuration
- `DEBUG`: Enable/disable debug mode
- `UPLOAD_FOLDER`: Directory for storing uploaded files
- `MAX_CONTENT_LENGTH`: Maximum file upload size (default: 16MB)
- `ALLOWED_EXTENSIONS`: Allowed file types (pdf, docx, txt)

## 🧠 How It Works

### 1. Resume Parsing
- Extracts text from PDF, DOCX, or TXT files
- Identifies key sections (skills, experience, education, etc.)
- Parses contact information
- Creates a structured representation of the resume

### 2. Job Analysis
- Extracts technical requirements and skills
- Identifies soft skills requirements
- Determines seniority level and experience needed
- Lists key technologies and frameworks

### 3. Matching Algorithm
The match score is calculated using weighted factors:
- **Skills Match (35%)**: TF-IDF similarity between resume and job skills
- **Experience Match (25%)**: Relevance of work history to job requirements
- **Technical Match (25%)**: Availability of required technologies
- **Education Match (10%)**: Degree and field relevance
- **Soft Skills Match (5%)**: Soft skills alignment

### 4. Resume Generation
- Uses the original resume as a template
- Highlights skills and experience relevant to the job
- Reorganizes content for better keyword placement
- Maintains original formatting and structure
- Applies ATS best practices

### 5. ATS Optimization
Evaluates resumes on:
- **Keyword Match (40%)**: Critical job keywords presence
- **Formatting (20%)**: ATS-friendly formatting
- **Power Words (20%)**: Action verb usage
- **Structure (20%)**: Proper resume sections and formatting

## 📊 Understanding Scores

### Match Score (0-100%)
- **80-100**: Excellent fit - Strong alignment with job requirements
- **60-80**: Good fit - Solid match with some gaps
- **40-60**: Fair fit - Basic qualifications match
- **0-40**: Poor fit - Significant skill/experience gaps

### ATS Score (0-100)
- **85-100**: Excellent - Will pass through ATS systems
- **70-85**: Good - Likely to be parsed correctly
- **50-70**: Fair - May have parsing issues
- **<50**: Poor - Needs formatting improvements

## 🎨 UI Components

### Upload Page
- Drag-and-drop file upload
- File format validation
- Resume summary display

### Job Analysis Page
- Large text area for job description
- Character count tracker
- Advanced tips for better analysis

### Results Page
- Overall match score visualization
- Detailed score breakdown charts
- Required skills display
- Key technologies list
- Role seniority information
- Generate button with confirmation

### Resume History
- List of all generated resumes
- Match and ATS scores for each
- Download buttons with timestamps

## 🔍 Technical Details

### Resume Parser
- Supports PDF, DOCX, TXT formats
- Uses PyPDF2, python-docx, and regex
- Extracts structured data from unstructured text
- Handles multiple resume formats

### Job Analyzer
- NLTK for natural language processing
- Keyword extraction using common patterns
- Tech skill identification
- Soft skill recognition

### Matcher
- Scikit-learn TF-IDF vectorizer for similarity
- Multi-factor scoring algorithm
- Weighted combination of different metrics
- Identifies missing and matched skills

### Resume Generator
- Preserves original document structure
- Dynamic content tailoring
- Smart action verb enhancement
- Template-based generation

### ATS Optimizer
- Analyzes formatting and structure
- Checks for ATS-unfriendly elements
- Counts power words and keywords
- Provides actionable recommendations

## 🚨 Limitations

- Large resumes (>20 pages) may have parsing issues
- Complex formatting may not be fully preserved
- Requires minimum 100 characters in job description
- File size limit: 16MB
- Session data is stored in memory (use database for production)

## 📈 Future Enhancements

- [ ] Database integration for persistent storage
- [ ] User authentication and accounts
- [ ] Integration with LinkedIn profiles
- [ ] Cover letter generation
- [ ] AI-powered content suggestions (OpenAI integration)
- [ ] Interview question generation
- [ ] Salary insights by job description
- [ ] Real-time collaboration features
- [ ] Analytics dashboard
- [ ] Export to multiple formats (PDF, Google Docs, etc.)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 💡 Tips for Best Results

1. **For Resume Upload:**
   - Use clear section headers (Experience, Education, Skills, etc.)
   - Keep formatting simple (avoid tables and graphics)
   - Use standard fonts (Arial, Calibri, Times New Roman)
   - Include all relevant work experience

2. **For Job Description:**
   - Paste the complete job description
   - Include all responsibilities and requirements
   - Add salary range if available
   - Include company information if relevant

3. **For Better Match Scores:**
   - Ensure your resume includes relevant keywords
   - Use industry-standard terminology
   - Quantify achievements where possible
   - Update your skills section regularly

## 🆘 Troubleshooting

### Backend won't start
- Check Python version (3.8+)
- Ensure all requirements are installed: `pip install -r requirements.txt`
- Check for port conflicts on 5000

### Frontend won't load
- Check Node.js version (16+)
- Clear npm cache: `npm cache clean --force`
- Delete node_modules and reinstall: `npm install`

### Resume upload failing
- Check file size (max 16MB)
- Ensure file format is PDF, DOCX, or TXT
- Check for special characters in filename

### Low match scores
- Ensure resume has detailed descriptions
- Use industry-standard terminology
- Include more quantifiable achievements
- Add relevant technologies and frameworks

## 📞 Support

For issues, questions, or feature requests, please open an issue on the GitHub repository.

---

**Created with ❤️ to help you land your dream job!**
