import React from 'react'
import './ATSScoreCard.css'

function ATSScoreCard({ atsScore }) {
  if (!atsScore && atsScore !== 0) return null

  const getATSColor = (score) => {
    if (score >= 75) return '#27ae60'
    if (score >= 50) return '#f39c12'
    return '#e74c3c'
  }

  const getATSRating = (score) => {
    if (score >= 85) return 'Excellent'
    if (score >= 70) return 'Good'
    if (score >= 50) return 'Fair'
    return 'Needs Work'
  }

  return (
    <div className="ats-score-card">
      <h3>ATS Compatibility Score</h3>
      <div
        className="ats-score-display"
        style={{ backgroundColor: getATSColor(atsScore) }}
      >
        <div className="ats-score-number">{atsScore}</div>
        <div className="ats-score-percent">%</div>
      </div>
      <div className="ats-rating">{getATSRating(atsScore)}</div>
      <p className="ats-description">
        How well your resume will be parsed by Applicant Tracking Systems
      </p>

      <div className="ats-tips">
        <h4>ATS Optimization Tips</h4>
        <ul>
          <li>✓ Use standard fonts (Arial, Calibri)</li>
          <li>✓ Avoid tables and graphics</li>
          <li>✓ Use simple formatting</li>
          <li>✓ Include relevant keywords</li>
          <li>✓ Use standard section headers</li>
        </ul>
      </div>
    </div>
  )
}

export default ATSScoreCard
