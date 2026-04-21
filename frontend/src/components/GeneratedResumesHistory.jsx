import React from 'react'
import './GeneratedResumesHistory.css'

function GeneratedResumesHistory({ resumes }) {
  if (!resumes || resumes.length === 0) return null

  const handleDownload = (downloadPath) => {
    window.location.href = downloadPath
  }

  return (
    <div className="generated-resumes-container">
      <h3>📥 Generated Resumes</h3>
      <div className="resumes-list">
        {resumes.map((resume, index) => (
          <div key={index} className="resume-item">
            <div className="resume-info">
              <div className="resume-header">
                <h4>{resume.filename}</h4>
                <span className="resume-number">#{index + 1}</span>
              </div>
              <p className="resume-date">
                Generated: {new Date(resume.timestamp).toLocaleString()}
              </p>
              <div className="resume-scores">
                <span className="score-badge match">
                  Match: {resume.matchScore}%
                </span>
                <span className="score-badge ats">
                  ATS: {resume.atsScore}
                </span>
              </div>
            </div>
            <button
              className="btn-download"
              onClick={() => handleDownload(resume.downloadPath)}
            >
              ⬇️ Download
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}

export default GeneratedResumesHistory
