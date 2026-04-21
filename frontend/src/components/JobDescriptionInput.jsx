import React, { useState } from 'react'
import './JobDescriptionInput.css'

function JobDescriptionInput({ onSubmit, isLoading }) {
  const [jobDescription, setJobDescription] = useState('')
  const [characterCount, setCharacterCount] = useState(0)

  const handleChange = (e) => {
    const text = e.target.value
    setJobDescription(text)
    setCharacterCount(text.length)
  }

  const handleSubmit = (e) => {
    e.preventDefault()

    if (jobDescription.trim().length < 100) {
      alert('Please enter a more detailed job description (at least 100 characters)')
      return
    }

    onSubmit(jobDescription)
  }

  return (
    <div className="job-input-container">
      <form onSubmit={handleSubmit} className="job-input-form">
        <div className="job-input-label-group">
          <label htmlFor="job-description" className="job-input-label">
            Job Description
          </label>
          <span className="character-count">
            {characterCount} characters (min: 100)
          </span>
        </div>

        <textarea
          id="job-description"
          className="job-input-textarea"
          value={jobDescription}
          onChange={handleChange}
          placeholder="Paste the job description here. Include responsibilities, requirements, skills, and any other relevant details..."
          rows="12"
        />

        <div className="job-input-actions">
          <button
            type="submit"
            className="btn-primary btn-analyze"
            disabled={isLoading || jobDescription.length < 100}
          >
            {isLoading ? 'Analyzing...' : 'Analyze Job Description'}
          </button>
        </div>
      </form>

      <div className="job-input-tips">
        <h4>Tips for Better Analysis</h4>
        <ul>
          <li>✓ Include the full job responsibilities</li>
          <li>✓ Paste all required skills and qualifications</li>
          <li>✓ Include technical requirements and tools</li>
          <li>✓ Add any nice-to-have qualifications</li>
          <li>✓ More detailed = Better match scoring</li>
        </ul>
      </div>
    </div>
  )
}

export default JobDescriptionInput
