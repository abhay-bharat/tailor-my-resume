# Project Architecture & Implementation Details

## System Overview

```
┌──────────────────────────────────────────────────────────────┐
│                      USER BROWSER                             │
│                   (React Vite App)                            │
│              Port 3000: http://localhost:3000                 │
└──────────────┬───────────────────────────────────────────────┘
               │
               │ HTTP/REST API
               │
┌──────────────▼───────────────────────────────────────────────┐
│                  FLASK API SERVER                             │
│              Port 5000: http://localhost:5000                 │
│                                                                │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │              API Routes (app.py)                        │  │
│  │  • /api/upload-base-resume                             │  │
│  │  • /api/analyze-job-description                        │  │
│  │  • /api/generate-tailored-resume                       │  │
│  │  • /api/download-resume/<id>/<file>                    │  │
│  │  • /api/get-session-history/<id>                       │  │
│  │  • /api/get-ats-optimization-tips                      │  │
│  └─────────────┬──────────────────────────────────────────┘  │
│                │                                                │
│  ┌─────────────▼──────────────────────────────────────────┐  │
│  │         Core Processing Modules                        │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ resume_parser.py                                │  │  │
│  │  │ • Parse PDF/DOCX/TXT files                       │  │  │
│  │  │ • Extract text and structure                     │  │  │
│  │  │ • Identify sections and keywords                 │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ job_analyzer.py                                 │  │  │
│  │  │ • Parse job descriptions                         │  │  │
│  │  │ • Extract requirements and skills                │  │  │
│  │  │ • Analyze seniority and experience level         │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ matcher.py                                      │  │  │
│  │  │ • Calculate match scores (0-100%)                │  │  │
│  │  │ • Compare skills, experience, education          │  │  │
│  │  │ • Identify matched and missing skills            │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ resume_generator.py                             │  │  │
│  │  │ • Generate tailored resumes                      │  │  │
│  │  │ • Highlight relevant experience                  │  │  │
│  │  │ • Preserve original formatting                   │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  │                                                          │  │
│  │  ┌──────────────────────────────────────────────────┐  │  │
│  │  │ ats_optimizer.py                                │  │  │
│  │  │ • Calculate ATS compatibility score              │  │  │
│  │  │ • Check formatting and structure                 │  │  │
│  │  │ • Suggest keyword improvements                   │  │  │
│  │  └──────────────────────────────────────────────────┘  │  │
│  └─────────────┬──────────────────────────────────────────┘  │
│                │                                                │
│  ┌─────────────▼──────────────────────────────────────────┐  │
│  │         Data Storage & Sessions                       │  │
│  │                                                          │  │
│  │  • In-Memory Session Storage (user_sessions dict)     │  │
│  │  • File uploads (temporary storage)                   │  │
│  │  • Generated resumes                                  │  │
│  │                                                          │  │
│  │  Future: Replace with Database (PostgreSQL, MongoDB)  │  │
│  └──────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Resume Upload Flow
```
User Upload
    ↓
Frontend (ResumeUpload.jsx) →POST→ /api/upload-base-resume
    ↓
Backend receives file
    ↓
resume_parser.py: parse_file()
    ├─ Detect file type (PDF/DOCX/TXT)
    ├─ Extract text
    ├─ Parse sections:
    │  ├─ Contact information
    │  ├─ Summary/Objective
    │  ├─ Skills
    │  ├─ Experience
    │  ├─ Education
    │  └─ Certifications
    ↓
Store in user_sessions[session_id]
    ↓
Return parsed data to frontend
    ↓
Display: Skills count, Experience count, Education
```

### 2. Job Analysis Flow
```
User inputs Job Description
    ↓
Frontend (JobDescriptionInput.jsx) →POST→ /api/analyze-job-description
    ↓
Backend receives job description + session_id
    ↓
job_analyzer.py: analyze_job_description()
    ├─ Extract technical skills (Python, React, etc.)
    ├─ Extract requirements/responsibilities
    ├─ Extract soft skills (Communication, Leadership)
    ├─ Determine seniority level (Junior/Mid/Senior)
    ├─ Extract key technologies
    └─ Analyze experience level needed
    ↓
matcher.py: calculate_match_score()
    ├─ Skills matching (35% weight)
    │  └─ TF-IDF similarity + keyword matching
    ├─ Experience matching (25% weight)
    │  └─ Relevance of work history
    ├─ Technical matching (25% weight)
    │  └─ Required technologies match
    ├─ Education matching (10% weight)
    │  └─ Degree/field alignment
    └─ Soft skills matching (5% weight)
    ↓
ats_optimizer.py: optimize()
    ├─ Check keyword presence (40% weight)
    ├─ Check formatting (20% weight)
    ├─ Check power words (20% weight)
    ├─ Check structure (20% weight)
    └─ Generate suggestions
    ↓
Return scores and analysis to frontend
    ↓
Display:
├─ Overall match score (0-100%)
├─ Breakdown by category
├─ Matched skills
├─ Missing skills
├─ ATS score
├─ Job analysis (skills, tech, seniority)
└─ Generate button
```

### 3. Resume Generation Flow
```
User clicks "Generate Tailored Resume"
    ↓
Frontend →POST→ /api/generate-tailored-resume
    ↓
Backend retrieves from session:
├─ Parsed resume data
├─ Job analysis data
└─ Match results
    ↓
resume_generator.py: generate_tailored_resume()
    ├─ Copy base resume template
    ├─ Generate tailored summary
    │  └─ Emphasize matched job skills
    ├─ Reorganize experience
    │  ├─ Highlight relevant roles
    │  ├─ Remove irrelevant details
    │  └─ Enhance action verbs
    ├─ Prioritize skills list
    │  └─ Move matched skills to top
    └─ Update/create sections
        └─ Ensure ATS-friendly formatting
    ↓
Save tailored resume to disk
    ↓
ats_optimizer.py: generate_optimization_suggestions()
    ├─ High priority: Missing critical keywords
    ├─ Medium priority: Formatting issues
    └─ Low priority: Enhancement opportunities
    ↓
Return download link and suggestions
    ↓
Frontend displays:
├─ Download button
├─ ATS score
└─ Optimization suggestions
    ↓
User downloads DOCX file
```

## Code Structure Details

### Backend Modules

#### resume_parser.py
- **Purpose**: Extract structured data from resume files
- **Key Methods**:
  - `parse_file()`: Main entry point
  - `_extract_from_pdf()`: PyPDF2 extraction
  - `_extract_from_docx()`: python-docx extraction
  - `_extract_sections()`: Parse different resume areas
  - `_extract_skills()`: NLP-based skill extraction
  - `_extract_experience()`: Career history parsing
  
**Data Structure**:
```python
{
    'raw_text': str,
    'contact': [emails, phones],
    'summary': [text lines],
    'skills': [skill names],
    'experience': [{'title': str, 'description': str}],
    'education': [{'degree': str, 'field': str}],
    'certifications': [cert names],
    'projects': [project details]
}
```

#### job_analyzer.py
- **Purpose**: Extract and analyze job requirements
- **Key Methods**:
  - `analyze_job_description()`: Main analysis
  - `_extract_skills()`: Required technical skills
  - `_extract_technologies()`: Tech stack detection
  - `_extract_soft_skills()`: People skills
  - `_determine_experience_level()`: Seniority detection
  
**Data Structure**:
```python
{
    'raw_text': str,
    'skills': [required skills],
    'responsibilities': [bullet points],
    'requirements': [must-haves],
    'qualifications': [nice-to-haves],
    'experience_level': 'entry|mid|senior',
    'key_technologies': [tech list],
    'soft_skills': [skills list],
    'seniority': 'Junior|Mid-Level|Senior|Principal'
}
```

#### matcher.py
- **Purpose**: Calculate job-resume match scores
- **Algorithm**:
  - TF-IDF vectorization for semantic similarity
  - Weighted scoring across 5 dimensions
  - Skill matching with fuzzy logic
  
**Scoring Formula**:
```
Overall Score = (
    Skills Match * 0.35 +
    Experience Match * 0.25 +
    Technical Match * 0.25 +
    Education Match * 0.10 +
    Soft Skills Match * 0.05
) × 100
```

#### resume_generator.py
- **Purpose**: Create tailored resumes
- **Key Methods**:
  - `generate_tailored_resume()`: Main generation
  - `_generate_tailored_summary()`: Customized objective
  - `_generate_tailored_experience()`: Highlighted bullets
  - `_generate_tailored_skills()`: Reordered skill list
  - `_enhance_action_verb()`: Stronger language

#### ats_optimizer.py
- **Purpose**: Optimize resume for ATS systems
- **Key Methods**:
  - `optimize()`: Main optimization analysis
  - `_check_keyword_match()`: Keyword presence
  - `_check_formatting()`: ATS-friendly formatting
  - `_check_power_words()`: Strong action verbs
  - `_check_structure()`: Resume sections

### Frontend Components

#### App.jsx
- **Role**: Main orchestration component
- **State Management**:
  - `sessionId`: User session identifier
  - `baseResumeData`: Parsed resume
  - `matchScore`: Job-resume match results
  - `atsScore`: ATS compatibility score
  - `generatedResumes`: History of tailored versions
- **Navigation**: Step-based (upload → job → results)

#### ResumeUpload.jsx
- **Role**: Drag-and-drop file upload
- **Features**:
  - File type validation
  - Drag-and-drop support
  - Progress indication
  - Error handling

#### JobDescriptionInput.jsx
- **Role**: Job description input form
- **Features**:
  - Large textarea for pasting
  - Character counter
  - Helpful tips
  - Real-time validation

#### MatchScoreDisplay.jsx
- **Role**: Visualize match scores
- **Features**:
  - Circular overall score
  - Category breakdown bars
  - Color-coded scores
  - Performance indicators

#### ATSScoreCard.jsx
- **Role**: Display ATS compatibility
- **Features**:
  - Large score display
  - Rating category
  - ATS best practices
  - Improvement tips

#### GeneratedResumesHistory.jsx
- **Role**: Manage generated resumes
- **Features**:
  - List of all generated versions
  - Scores for each version
  - One-click download
  - Timestamp tracking

## Database Schema (Future)

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Sessions table
CREATE TABLE sessions (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    base_resume_path VARCHAR(255),
    parsed_resume JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Job analyses table
CREATE TABLE job_analyses (
    id UUID PRIMARY KEY,
    session_id UUID REFERENCES sessions(id),
    job_description TEXT,
    analysis_data JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Match results table
CREATE TABLE match_results (
    id UUID PRIMARY KEY,
    job_analysis_id UUID REFERENCES job_analyses(id),
    overall_score FLOAT,
    skills_score FLOAT,
    experience_score FLOAT,
    technical_score FLOAT,
    education_score FLOAT,
    soft_skills_score FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Generated resumes table
CREATE TABLE generated_resumes (
    id UUID PRIMARY KEY,
    job_analysis_id UUID REFERENCES job_analyses(id),
    file_path VARCHAR(255),
    ats_score INTEGER,
    match_score FLOAT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

## API Specifications

### Request/Response Examples

See [README.md](README.md) for detailed API endpoint documentation.

## Security Considerations

1. **File Upload**:
   - Max 16MB file size
   - Whitelist extensions (pdf, docx, txt)
   - Scan for malicious content

2. **Session Management**:
   - Current: In-memory (single server)
   - Production: Use Redis or database

3. **CORS**:
   - Configured for localhost
   - Update for production domains

4. **Environment Variables**:
   - API keys in .env
   - Never commit .env file

## Performance Optimization

### Current Bottlenecks
1. **Resume parsing**: O(n) where n = file size
2. **Job analysis**: O(m) where m = job description length
3. **Matching**: TF-IDF vectorization is O(n*m)

### Optimization Strategies
1. **Caching**: Cache parsed resumes
2. **Database**: Index frequently searched terms
3. **Async processing**: Background jobs for heavy lifting
4. **CDN**: Serve static frontend from CDN

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock external dependencies
- Test edge cases

### Integration Tests
- Test API endpoints
- Test full workflows
- Test error handling

### E2E Tests
- Test from UI perspective
- Test all user flows
- Test across browsers

## Monitoring & Logging

### Backend Logging
```python
import logging
logger = logging.getLogger(__name__)
logger.info('User uploaded resume')
logger.error('Resume parsing failed')
```

### Frontend Logging
```javascript
console.log('Match score calculated:', score)
console.error('API error:', error)
```

### Metrics to Track
- Upload success rate
- Average parsing time
- Match score distribution
- Download frequency
- Error frequency

## Scalability Considerations

1. **Horizontal Scaling**:
   - Stateless API servers
   - Load balancer (nginx, HAProxy)
   - Shared file storage (S3, Azure Blob)
   - Central database

2. **Vertical Scaling**:
   - Increase server RAM
   - Use faster processors
   - Optimize algorithms

3. **Caching Layer**:
   - Redis for parsed results
   - CDN for frontend assets
   - Browser caching for resumes

---

This architecture provides a solid foundation for a resume tailoring application with room for growth and optimization.
