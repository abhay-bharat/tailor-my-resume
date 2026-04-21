# Quick Start Guide

## 🚀 Fast Setup (5 minutes)

### Option 1: Manual Setup

#### 1. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv

# Activate (choose based on your OS)
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run backend
python app.py
```

#### 2. Frontend Setup (in a new terminal)
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run frontend
npm run dev
```

#### 3. Open Application
Navigate to `http://localhost:3000` in your browser.

---

### Option 2: Docker Setup (Requires Docker & Docker Compose)

```bash
# From the root directory
docker-compose up --build
```

Access the application at `http://localhost:3000`

---

## 📝 First Use Walkthrough

### Step 1: Upload Your Resume
1. Click the upload area or select a file
2. Choose your resume (PDF, DOCX, or TXT)
3. Click "Upload Resume"

**Supported formats:**
- 📄 PDF (.pdf)
- 📘 Word Document (.docx)
- 📝 Text File (.txt)

### Step 2: Enter Job Description
1. Paste the complete job description
2. Include:
   - Job responsibilities
   - Required skills
   - Experience level
   - Technologies needed
   - Nice-to-have qualifications
3. Click "Analyze Job Description"

### Step 3: Review Match Score
The system will show:
- **Overall Match %**: How well your resume aligns
- **Skill Match**: Technical skills alignment
- **Experience Match**: Work history relevance
- **Technical Match**: Required technologies match
- **ATS Score**: How well ATS systems will parse your resume

### Step 4: Generate Tailored Resume
If the match score is acceptable:
1. Review the matched and missing skills
2. Click "Generate Tailored Resume"
3. Download your customized resume

### Step 5: Download & Use
1. Click the download button
2. Use the tailored resume for your application
3. Each generated resume is version-controlled

---

## 🎯 Understanding the Scores

### Match Score Interpretation
- **80-100%**: Excellent fit - Apply with confidence
- **60-80%**: Good fit - Strong candidate
- **40-60%**: Fair fit - Consider tailoring before applying
- **0-40%**: Poor fit - Major skill gaps

### ATS Score Tips
- **85+**: Great! Your resume will parse correctly
- **70-85**: Good, but some improvements possible
- **50-70**: Consider formatting improvements
- **<50**: Needs significant formatting changes

---

## 🔧 Configuration

### Database (Optional for Production)
To use a database instead of in-memory storage:

1. Install Flask-SQLAlchemy:
   ```bash
   pip install Flask-SQLAlchemy
   ```

2. Update `backend/app.py` to use SQLAlchemy

### OpenAI Integration (Optional)
To enable AI-powered suggestions:

1. Get an API key from [OpenAI](https://openai.com/api/)
2. Set in `backend/.env`:
   ```
   OPENAI_API_KEY=your_key_here
   ```

---

## ❓ Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check port availability
# Port 5000 might be in use - change in app.py
```

### Frontend won't load
```bash
# Clear npm cache
npm cache clean --force

# Reinstall packages
rm -rf node_modules package-lock.json
npm install

# Try different port
# Edit vite.config.js: server.port = 3001
```

### Resume upload fails
- File size must be under 16MB
- Only PDF, DOCX, and TXT formats supported
- Check filename doesn't have special characters

### Low match scores
- Ensure resume has detailed bullet points
- Include relevant keywords and technologies
- Use industry-standard terminology
- Add measurable achievements

---

## 📊 Example Usage

### Sample Job Description (for testing)
```
Senior Software Engineer - Full Stack

We are looking for an experienced Full Stack Engineer with:

Requirements:
- 5+ years of software development experience
- Expert in Python and JavaScript/TypeScript
- Strong React or Vue.js knowledge
- Experience with PostgreSQL and MongoDB
- AWS or Google Cloud Platform experience
- Docker and Kubernetes knowledge
- CI/CD pipeline experience (Jenkins, GitLab CI)

Nice to have:
- Microservices architecture experience
- GraphQL knowledge
- Machine Learning basics
- Open source contributions

Responsibilities:
- Design and implement scalable systems
- Lead technical design reviews
- Mentor junior developers
- Improve code quality and testing
- Optimize application performance
```

---

## 🎨 Customization

### Change Primary Color
Edit `frontend/src/App.css`:
```css
background: linear-gradient(135deg, #YOUR_COLOR_1 0%, #YOUR_COLOR_2 100%);
```

### Adjust Match Score Weights
Edit `backend/modules/matcher.py`:
```python
overall_score = (
    skills_score * 0.35 +      # Adjust these weights
    experience_score * 0.25 +
    technical_score * 0.25 +
    education_score * 0.10 +
    soft_skills_score * 0.05
)
```

---

## 📚 Additional Resources

### Resume Writing Tips
- [Robert Half Resume Guide](https://www.roberthalf.com/blog/how-to-write-a-great-resume)
- [ATS-Friendly Resumes](https://www.acsm.org/files/File/Appendix_J_Resume_Format___ATS.pdf)

### Job Description Analysis
- How to identify key skills from job postings
- Keyword matching strategies

### ATS Best Practices
- Formatting for ATS systems
- Common parsing issues
- Keyword placement strategies

---

## 🚀 Performance Tips

1. **Resume Size**: Keep under 2MB for faster processing
2. **Job Description**: 200-1000 words is ideal
3. **File Format**: DOCX processes faster than PDF
4. **Keywords**: Use at least 5-10 relevant keywords

---

## 🆘 Still Need Help?

1. Check the main [README.md](README.md) for detailed documentation
2. Review the error messages in the browser console (F12)
3. Check backend logs in the terminal
4. Try with a simpler resume and job description first

---

## 📈 Next Steps

After generating your first resume:
1. Review the ATS optimization suggestions
2. Incorporate missing keywords
3. Update your base resume with those additions
4. Test with multiple job descriptions
5. Compare different versions
6. Download your best match

---

**Happy job hunting! 🎯**
