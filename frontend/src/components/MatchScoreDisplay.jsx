import React from 'react'
import './MatchScoreDisplay.css'

function MatchScoreDisplay({ matchScore }) {
  if (!matchScore) return null

  const getScoreColor = (score) => {
    if (score >= 80) return '#27ae60'
    if (score >= 60) return '#f39c12'
    return '#e74c3c'
  }

  const getScoreLabel = (score) => {
    if (score >= 80) return 'Excellent'
    if (score >= 60) return 'Good'
    if (score >= 40) return 'Fair'
    return 'Poor'
  }

  return (
    <div className="match-score-display">
      <div className="overall-score-card">
        <h3>Overall Match Score</h3>
        <div
          className="score-circle"
          style={{ borderColor: getScoreColor(matchScore.overall) }}
        >
          <div className="score-number">{matchScore.overall}%</div>
          <div
            className="score-label"
            style={{ color: getScoreColor(matchScore.overall) }}
          >
            {getScoreLabel(matchScore.overall)}
          </div>
        </div>
        <p className="score-description">
          Your resume matches the job requirements
        </p>
      </div>

      <div className="score-breakdown">
        <h3>Score Breakdown</h3>
        <div className="score-item">
          <div className="score-name">Skills Match</div>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{
                width: `${matchScore.skills}%`,
                backgroundColor: getScoreColor(matchScore.skills)
              }}
            />
          </div>
          <div className="score-value">{matchScore.skills}%</div>
        </div>

        <div className="score-item">
          <div className="score-name">Experience</div>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{
                width: `${matchScore.experience}%`,
                backgroundColor: getScoreColor(matchScore.experience)
              }}
            />
          </div>
          <div className="score-value">{matchScore.experience}%</div>
        </div>

        <div className="score-item">
          <div className="score-name">Technical Match</div>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{
                width: `${matchScore.technical}%`,
                backgroundColor: getScoreColor(matchScore.technical)
              }}
            />
          </div>
          <div className="score-value">{matchScore.technical}%</div>
        </div>

        <div className="score-item">
          <div className="score-name">Education</div>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{
                width: `${matchScore.education}%`,
                backgroundColor: getScoreColor(matchScore.education)
              }}
            />
          </div>
          <div className="score-value">{matchScore.education}%</div>
        </div>

        <div className="score-item">
          <div className="score-name">Soft Skills</div>
          <div className="score-bar">
            <div
              className="score-fill"
              style={{
                width: `${matchScore.soft_skills}%`,
                backgroundColor: getScoreColor(matchScore.soft_skills)
              }}
            />
          </div>
          <div className="score-value">{matchScore.soft_skills}%</div>
        </div>
      </div>
    </div>
  )
}

export default MatchScoreDisplay
