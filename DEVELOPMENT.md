# Development Guide

This guide is for developers who want to extend or modify the Resume Generator application.

## Project Structure

```
resume-generator/
├── backend/                          # Flask API
│   ├── app.py                       # Main application entry point
│   ├── config.py                    # Configuration management
│   ├── requirements.txt             # Python dependencies
│   ├── Dockerfile                   # Docker configuration
│   ├── .env.example                 # Environment variables template
│   ├── modules/                     # Core modules
│   │   ├── __init__.py
│   │   ├── resume_parser.py         # Resume parsing logic
│   │   ├── job_analyzer.py          # Job description analysis
│   │   ├── matcher.py               # Matching algorithm
│   │   ├── resume_generator.py      # Tailored resume generation
│   │   └── ats_optimizer.py         # ATS score calculation
│   └── uploads/                     # Temporary file storage
│
├── frontend/                         # React Vite application
│   ├── index.html                   # HTML entry point
│   ├── package.json                 # Node.js dependencies
│   ├── vite.config.js              # Vite configuration
│   ├── Dockerfile                   # Docker configuration
│   ├── .env.example                 # Environment variables template
│   ├── public/                      # Static assets
│   └── src/                         # React source code
│       ├── main.jsx                 # React entry point
│       ├── App.jsx                  # Main Application component
│       ├── App.css                  # Global styles
│       └── components/              # Reusable components
│           ├── ResumeUpload/
│           ├── JobDescriptionInput/
│           ├── MatchScoreDisplay/
│           ├── ATSScoreCard/
│           └── GeneratedResumesHistory/
│
├── README.md                         # Main documentation
├── QUICKSTART.md                     # Quick start guide
├── DEVELOPMENT.md                    # This file
├── docker-compose.yml               # Docker Compose configuration
├── setup.sh                         # Setup script
├── run-local.sh                     # Local development script
└── .gitignore                       # Git ignore rules
```

## Backend Development

### Adding New API Endpoints

1. **Create the endpoint in `app.py`:**

```python
@app.route('/api/new-endpoint', methods=['POST'])
def new_endpoint():
    """Your endpoint description"""
    try:
        data = request.get_json()
        
        # Your logic here
        
        return jsonify({
            'success': True,
            'data': result
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

2. **Test with curl:**

```bash
curl -X POST http://localhost:5000/api/new-endpoint \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}'
```

### Modifying the Matching Algorithm

The matching algorithm is in `modules/matcher.py`. To adjust weights:

```python
def calculate_match_score(self, resume_data, job_data):
    # Current weights:
    overall_score = (
        skills_score * 0.35 +           # Skills importance
        experience_score * 0.25 +       # Experience importance
        technical_score * 0.25 +        # Technical fit importance
        education_score * 0.10 +        # Education importance
        soft_skills_score * 0.05        # Soft skills importance
    )
    # Adjust these to prioritize different factors
```

### Adding Support for New File Formats

1. **Update `config.py`:**

```python
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt', 'odt'}  # Add 'odt' for example
```

2. **Update `resume_parser.py`:**

```python
def parse_file(self, file_path: str):
    if file_path.endswith('.odt'):
        text = self._extract_from_odt(file_path)
    # ...

def _extract_from_odt(self, file_path: str) -> str:
    # Implement ODT extraction logic
    pass
```

### Adding Database Support

1. **Install Flask-SQLAlchemy:**

```bash
pip install Flask-SQLAlchemy
```

2. **Create models:**

```python
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class UserSession(db.Model):
    id = db.Column(db.String(120), primary_key=True)
    user_id = db.Column(db.String(120))
    resume_path = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

class GeneratedResume(db.Model):
    id = db.Column(db.String(120), primary_key=True)
    session_id = db.Column(db.String(120), db.ForeignKey('user_session.id'))
    match_score = db.Column(db.Float)
    ats_score = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)
```

## Frontend Development

### Creating a New Component

1. **Create component file:**

```jsx
// src/components/MyComponent.jsx
import React, { useState } from 'react'
import './MyComponent.css'

function MyComponent({ props }) {
  const [state, setState] = useState('')
  
  return (
    <div className="my-component">
      {/* Component JSX */}
    </div>
  )
}

export default MyComponent
```

2. **Create stylesheet:**

```css
/* src/components/MyComponent.css */
.my-component {
  padding: 1rem;
  background: white;
  border-radius: 8px;
}
```

3. **Use in App:**

```jsx
import MyComponent from './components/MyComponent'

function App() {
  return <MyComponent />
}
```

### State Management

Currently using React's built-in `useState`. For larger applications, consider:

- **Redux:** `npm install redux react-redux`
- **Zustand:** `npm install zustand`
- **Recoil:** `npm install recoil`

### Adding a New Page

1. **Create page component:**

```jsx
// src/pages/NewPage.jsx
import React from 'react'
import './NewPage.css'

function NewPage() {
  return (
    <div className="new-page">
      {/* Page content */}
    </div>
  )
}

export default NewPage
```

2. **Add routing in App.jsx:**

```jsx
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import NewPage from './pages/NewPage'

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/new-page" element={<NewPage />} />
      </Routes>
    </BrowserRouter>
  )
}
```

### Styling with CSS

Current approach uses vanilla CSS with BEM naming convention.

Example:
```css
.match-score-display {
  ...
}

.match-score-display__title {
  ...
}

.match-score-display--active {
  ...
}
```

For future enhancements, consider:
- **Tailwind CSS:** `npm install -D tailwindcss`
- **Styled Components:** `npm install styled-components`
- **CSS Modules:** `*.module.css`

## Testing

### Backend Testing

1. **Install pytest:**

```bash
pip install pytest
```

2. **Create test file:**

```python
# backend/tests/test_matcher.py
import pytest
from modules.matcher import ResumeMatcher

def test_calculate_match_score():
    matcher = ResumeMatcher()
    resume_data = {...}
    job_data = {...}
    
    result = matcher.calculate_match_score(resume_data, job_data)
    
    assert result['overall_score'] >= 0
    assert result['overall_score'] <= 100
```

3. **Run tests:**

```bash
pytest backend/tests/
```

### Frontend Testing

1. **Install Vitest:**

```bash
npm install -D vitest @testing-library/react @testing-library/jest-dom
```

2. **Create test:**

```jsx
// frontend/src/components/__tests__/MatchScoreDisplay.test.jsx
import { render, screen } from '@testing-library/react'
import MatchScoreDisplay from '../MatchScoreDisplay'
import { describe, it, expect } from 'vitest'

describe('MatchScoreDisplay', () => {
  it('renders match score', () => {
    render(<MatchScoreDisplay matchScore={{overall: 85}} />)
    expect(screen.getByText('85%')).toBeInTheDocument()
  })
})
```

3. **Run tests:**

```bash
npm run test
```

## Performance Optimization

### Backend Optimization

1. **Cache expensive operations:**

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def analyze_job_description(self, jd_text):
    # This will be cached
    pass
```

2. **Use database indexes:**

```python
class GeneratedResume(db.Model):
    id = db.Column(db.String(120), primary_key=True, index=True)
    session_id = db.Column(db.String(120), db.ForeignKey('user_session.id'), index=True)
```

### Frontend Optimization

1. **Lazy load components:**

```jsx
import { lazy, Suspense } from 'react'

const GeneratedResumesHistory = lazy(() => 
  import('./components/GeneratedResumesHistory')
)

<Suspense fallback={<div>Loading...</div>}>
  <GeneratedResumesHistory />
</Suspense>
```

2. **Memoize components:**

```jsx
import { memo } from 'react'

const MatchScoreDisplay = memo(({ matchScore }) => {
  // Component won't re-render if props unchanged
})
```

## Deployment

### Deploy to Heroku

1. **Create Procfile:**

```
web: gunicorn backend.app:app
```

2. **Push to Heroku:**

```bash
heroku create resume-generator
git push heroku main
```

### Deploy to AWS

1. **Use Elastic Beanstalk:**

```bash
eb init
eb create
eb deploy
```

2. **Use S3 + CloudFront for frontend:**

```bash
npm run build
aws s3 cp dist/ s3://your-bucket/ --recursive
```

### Deploy with Docker

```bash
docker-compose up -d
```

## Debugging

### Backend Debugging

1. **Use Flask debugger:**

```python
app.run(debug=True)
```

2. **Add logging:**

```python
import logging
logger = logging.getLogger(__name__)
logger.debug('Debug message')
logger.error('Error message')
```

3. **Use pdb:**

```python
import pdb; pdb.set_trace()
```

### Frontend Debugging

1. **Browser DevTools:**
   - Press F12
   - Check Console tab
   - Use Sources/Debugger tab
   - Inspect Network tab for API calls

2. **Add console logs:**

```jsx
console.log('Value:', value)
console.error('Error:', error)
```

## Contributing

1. **Fork the repository**
2. **Create a feature branch:**

```bash
git checkout -b feature/my-feature
```

3. **Make changes and commit:**

```bash
git add .
git commit -m "Add my feature"
```

4. **Push and create Pull Request:**

```bash
git push origin feature/my-feature
```

## Code Style

### Python (PEP 8)

```bash
pip install flake8 black
black backend/
flake8 backend/
```

### JavaScript (ESLint)

```bash
npm install -D eslint
npx eslint src/
```

## Troubleshooting Development Issues

### Port conflicts

```bash
# Find process using port 5000
lsof -i :5000
kill -9 <PID>

# Or use a different port
python app.py --port 5001
```

### Module not found errors

```bash
# Backend
pip install -r requirements.txt --force-reinstall

# Frontend
npm install --legacy-peer-deps
```

### CORS issues

```python
# Already configured in app.py
CORS(app)
```

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [Vite Documentation](https://vitejs.dev/)
- [Scikit-learn](https://scikit-learn.org/)
- [Python-docx](https://python-docx.readthedocs.io/)

## Support

For development questions or issues, please open an issue on GitHub.
