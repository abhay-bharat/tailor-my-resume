import React, { useState } from 'react'
import axios from 'axios'
import './App.css'
import ResumeUpload from './components/ResumeUpload'
import JobDescriptionInput from './components/JobDescriptionInput'
import MatchScoreDisplay from './components/MatchScoreDisplay'
import ATSScoreCard from './components/ATSScoreCard'
import GeneratedResumesHistory from './components/GeneratedResumesHistory'

function App() {
  const [sessionId, setSessionId] = useState(null)
  const [baseResumeData, setBaseResumeData] = useState(null)
  const [jobAnalysis, setJobAnalysis] = useState(null)
  const [matchScore, setMatchScore] = useState(null)
  const [atsScore, setATSScore] = useState(null)
  const [Loading, setLoading] = useState(false)
  const [generatedResumes, setGeneratedResumes] = useState([])
  const [showGenerateBtn, setShowGenerateBtn] = useState(false)
  const [currentStep, setCurrentStep] = useState('upload') // upload -> job -> results

  const handleResumeUpload = (uploadedData) => {
    setSessionId(uploadedData.session_id)
    setBaseResumeData(uploadedData.resume_data)
    setCurrentStep('job')
  }

  const handleJobDescriptionSubmit = async (jobDescription) => {
    setLoading(true)
    try {
      const response = await axios.post('/api/analyze-job-description', {
        session_id: sessionId,
        job_description: jobDescription
      })

      setJobAnalysis(response.data.job_analysis)
      setMatchScore(response.data.match_score)
      setATSScore(response.data.ats_score)
      setShowGenerateBtn(true)
      setCurrentStep('results')
    } catch (error) {
      alert('Error analyzing job description: ' + error.message)
    } finally {
      setLoading(false)
    }
  }

  const handleGenerateTailoredResume = async () => {
    setLoading(true)
    try {
      const response = await axios.post('/api/generate-tailored-resume', {
        session_id: sessionId
      })

      const newResume = {
        filename: response.data.download_path.split('/').pop(),
        timestamp: new Date().toISOString(),
        matchScore: matchScore?.overall || 0,
        atsScore: response.data.ats_score,
        downloadPath: response.data.download_path
      }

      setGeneratedResumes([...generatedResumes, newResume])
      alert('Resume generated successfully! Download it using the link below.')
    } catch (error) {
      alert('Error generating resume: ' + error.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="header-content">
          <h1>📄 Resume Tailor</h1>
          <p>Transform your resume to match any job description</p>
        </div>
      </header>

      <main className="app-main">
        <div className="container">
          {currentStep === 'upload' && (
            <ResumeUpload onUploadSuccess={handleResumeUpload} />
          )}

          {currentStep === 'job' && (
            <div className="step-container">
              <div className="step-info">
                <h2>Step 2: Analyze Job Description</h2>
                <p>Paste the job description you're applying for</p>
              </div>
              <JobDescriptionInput
                onSubmit={handleJobDescriptionSubmit}
                isLoading={Loading}
              />
              <button 
                className="btn-back"
                onClick={() => setCurrentStep('upload')}
              >
                ← Back to Upload
              </button>
            </div>
          )}

          {currentStep === 'results' && (
            <div className="results-container">
              <div className="results-header">
                <h2>Job Match Analysis</h2>
                <button 
                  className="btn-back"
                  onClick={() => setCurrentStep('job')}
                >
                  ← Analyze Different Job
                </button>
              </div>

              <div className="results-grid">
                <MatchScoreDisplay matchScore={matchScore} />
                <ATSScoreCard atsScore={atsScore} />
              </div>

              <div className="job-analysis-section">
                <div className="analysis-card">
                  <h3>Required Skills</h3>
                  <div className="skills-list">
                    {jobAnalysis?.skills_required?.map((skill, idx) => (
                      <span key={idx} className="skill-tag">
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="analysis-card">
                  <h3>Key Technologies</h3>
                  <div className="skills-list">
                    {jobAnalysis?.key_technologies?.map((tech, idx) => (
                      <span key={idx} className="tech-tag">
                        {tech}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="analysis-card">
                  <h3>Role Level</h3>
                  <p className="seniority-level">{jobAnalysis?.seniority}</p>
                  <p className="experience-level">{jobAnalysis?.experience_level}</p>
                </div>
              </div>

              {showGenerateBtn && (
                <div className="generate-section">
                  <h3>Next Step: Generate Tailored Resume</h3>
                  <p>Customize your resume to better match this job description</p>
                  <button
                    className="btn-primary btn-generate"
                    onClick={handleGenerateTailoredResume}
                    disabled={Loading}
                  >
                    {Loading ? 'Generating...' : 'Generate Tailored Resume'}
                  </button>
                </div>
              )}

              {generatedResumes.length > 0 && (
                <GeneratedResumesHistory resumes={generatedResumes} />
              )}
            </div>
          )}
        </div>
      </main>

      <footer className="app-footer">
        <p>© 2024 Resume Tailor. Optimize your resume for every job application.</p>
      </footer>
    </div>
  )
}

export default App
