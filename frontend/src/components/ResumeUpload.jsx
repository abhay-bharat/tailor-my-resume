import React, { useState } from 'react'
import axios from 'axios'
import './ResumeUpload.css'

function ResumeUpload({ onUploadSuccess }) {
  const [file, setFile] = useState(null)
  const [uploading, setUploading] = useState(false)
  const [dragActive, setDragActive] = useState(false)

  const handleDrag = (e) => {
    e.preventDefault()
    e.stopPropagation()
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true)
    } else if (e.type === "dragleave") {
      setDragActive(false)
    }
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.stopPropagation()
    setDragActive(false)

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const droppedFile = e.dataTransfer.files[0]
      if (isValidFile(droppedFile)) {
        setFile(droppedFile)
      } else {
        alert('Please upload a valid file (PDF, DOCX, or TXT)')
      }
    }
  }

  const handleFileChange = (e) => {
    const selectedFile = e.target.files?.[0]
    if (selectedFile && isValidFile(selectedFile)) {
      setFile(selectedFile)
    } else {
      alert('Please upload a valid file (PDF, DOCX, or TXT)')
    }
  }

  const isValidFile = (file) => {
    const validExtensions = ['pdf', 'docx', 'txt']
    const fileExtension = file.name.split('.').pop().toLowerCase()
    return validExtensions.includes(fileExtension)
  }

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (!file) {
      alert('Please select a file')
      return
    }

    setUploading(true)

    try {
      const formData = new FormData()
      formData.append('file', file)

      const response = await axios.post('/api/upload-base-resume', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })

      if (response.data.success) {
        onUploadSuccess(response.data)
      } else {
        alert('Upload failed: ' + response.data.error)
      }
    } catch (error) {
      alert('Error uploading file: ' + error.message)
    } finally {
      setUploading(false)
    }
  }

  return (
    <div className="resume-upload-container">
      <div className="upload-card">
        <div className="upload-header">
          <h2>Step 1: Upload Your Base Resume</h2>
          <p>Upload your current resume that we'll tailor to job descriptions</p>
        </div>

        <form onSubmit={handleSubmit} className="upload-form">
          <div
            className={`upload-area ${dragActive ? 'active' : ''}`}
            onDragEnter={handleDrag}
            onDragLeave={handleDrag}
            onDragOver={handleDrag}
            onDrop={handleDrop}
          >
            <div className="upload-icon">📄</div>
            <h3>Drag and drop your resume here</h3>
            <p>or click below to select a file</p>
            <input
              type="file"
              id="file-input"
              onChange={handleFileChange}
              accept=".pdf,.docx,.txt"
              style={{ display: 'none' }}
            />
          </div>

          <label htmlFor="file-input" className="file-label">
            <button
              type="button"
              className="btn-select"
              onClick={(e) => {
                e.preventDefault()
                document.getElementById('file-input').click()
              }}
            >
              Select File
            </button>
          </label>

          {file && (
            <div className="file-info">
              <p>
                <strong>Selected:</strong> {file.name}
              </p>
              <p className="file-size">Size: {(file.size / 1024).toFixed(2)} KB</p>
            </div>
          )}

          <button
            type="submit"
            className="btn-primary btn-upload"
            disabled={!file || uploading}
          >
            {uploading ? 'Uploading...' : 'Upload Resume'}
          </button>
        </form>

        <div className="supported-formats">
          <h4>Supported Formats</h4>
          <ul>
            <li>📄 PDF (.pdf)</li>
            <li>📘 Word (.docx)</li>
            <li>📝 Text (.txt)</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default ResumeUpload
