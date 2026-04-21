# Resume Generator - Complete Setup Instructions

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Verification](#verification)
4. [Troubleshooting](#troubleshooting)
5. [Next Steps](#next-steps)

---

## System Requirements

### Minimum Requirements
- **OS**: Windows, macOS, or Linux
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 500MB available
- **Python**: 3.8 or higher
- **Node.js**: 16 or higher

### Optional
- Docker & Docker Compose (for containerized deployment)
- Git (for version control)

---

## Installation Steps

### Step 1: Clone/Download the Repository

```bash
# If you have git:
git clone <repository-url>
cd resume-generator

# Or manually extract the files to a directory
```

### Step 2: Backend Setup

#### 2a. Navigate to Backend Directory
```bash
cd backend
```

#### 2b. Create Virtual Environment
**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2c. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### 2d. Configure Environment
```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your settings (optional)
# Most defaults should work fine
```

#### 2e. Verify Backend Works
```bash
python app.py
```

You should see:
```
* Running on http://127.0.0.1:5000
```

**Leave this running** and open a new terminal for the frontend.

### Step 3: Frontend Setup (New Terminal)

#### 3a. Navigate to Frontend Directory
```bash
cd frontend
```

#### 3b. Install Dependencies
```bash
npm install
```

#### 3c. Configure Environment (Optional)
```bash
# Copy the example env file
cp .env.example .env.local
```

#### 3d. Start Development Server
```bash
npm run dev
```

You should see:
```
VITE v4.5.0  ready in XXX ms

➜  Local:   http://localhost:3000/
```

### Step 4: Access the Application

Open your browser and navigate to:
```
http://localhost:3000
```

---

## Verification

### Checklist:
- [ ] Backend running on `http://localhost:5000`
- [ ] Frontend running on `http://localhost:3000`
- [ ] Can access the application in browser
- [ ] Upload button is visible
- [ ] File upload accepts PDF/DOCX/TXT

### Test the Application:
1. Upload a sample resume (use any PDF/DOCX as test)
2. Paste a sample job description
3. Click "Analyze Job Description"
4. Verify scores are displayed
5. Click "Generate Tailored Resume"

---

## Troubleshooting

### Backend Issues

#### Error: "Python not found"
```bash
# Verify Python installation
python --version

# If not found, download from python.org
# Add Python to PATH if needed
```

#### Error: "ModuleNotFoundError"
```bash
# Ensure virtual environment is activated
# Then reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

#### Error: "Address already in use" (Port 5000)
```bash
# Find and kill the process using port 5000
# On Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On macOS/Linux:
lsof -i :5000
kill -9 <PID>

# Or change port in app.py:
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
```

### Frontend Issues

#### Error: "npm not found"
```bash
# Download Node.js from nodejs.org
# Node.js includes npm

# Verify after installation
npm --version
```

#### Error: "Module not found"
```bash
# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

#### Error: "Port 3000 already in use"
```bash
# Find and kill the process
# On Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# On macOS/Linux:
lsof -i :3000
kill -9 <PID>

# Or change port in vite.config.js:
server: {
    port: 3001,
```

### File Upload Issues

#### File not uploading
- Check file size (max 16MB)
- Ensure format is PDF, DOCX, or TXT
- Check browser console (F12) for errors
- Check backend logs for error messages

#### "Invalid file format" error
- Only PDF (.pdf), Word (.docx), and Text (.txt) files are supported
- Rename files if they have special characters

### Resume Parsing Issues

#### Resume data not extracted
- Check if original resume has clear section headers
- Verify text is selectable (not scanned image)
- Try converting PDF to DOCX first
- Check backend logs for parsing errors

---

## Production Deployment

### Using Docker

```bash
# Build and run with Docker Compose
docker-compose up --build

# Access at http://localhost:3000
```

### Manual Deployment

#### Backend (Production)

1. Install gunicorn:
```bash
pip install gunicorn
```

2. Run with gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### Frontend (Production)

1. Build frontend:
```bash
npm run build
```

2. Deploy the `dist/` folder to a web server (Netlify, Vercel, AWS S3, etc.)

3. Update API URL in production `.env`:
```
VITE_API_URL=https://your-api-domain.com
```

---

## Next Steps

### 1. Customize the Application
- Read [DEVELOPMENT.md](DEVELOPMENT.md) for extending functionality
- Customize colors in `frontend/src/App.css`
- Adjust matching weights in `backend/modules/matcher.py`

### 2. Add Your Content
- Create sample resumes and job descriptions
- Test the matching algorithm
- Adjust weights based on your needs

### 3. Deploy
- Follow [README.md](README.md) deployment section
- Set up CI/CD pipeline
- Configure production database

### 4. Integrate with Your Workflow
- Use in your job search process
- Iterate and improve matching algorithm
- Gather feedback and enhance features

---

## Tips for Success

### Resume Tips
1. **Format**: Use clear section headers (Experience, Skills, Education, etc.)
2. **Content**: Include quantifiable achievements
3. **Keywords**: Use industry-standard terminology
4. **Details**: Add technologies, frameworks, and methodologies

### Job Description Tips
1. **Completeness**: Paste the entire job description
2. **Detail**: Include all responsibilities and requirements
3. **Format**: Keep original formatting (helps parsing)
4. **Length**: Minimum 100 characters for good analysis

### Tailored Resume Tips
1. **Keywords**: Ensure matched keywords are in resume
2. **Format**: Maintain consistent formatting
3. **ATS**: Review ATS score and suggestions
4. **Customization**: Further edit generated resume if needed

---

## Support & Help

### Documentation
- [README.md](README.md) - Full documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [DEVELOPMENT.md](DEVELOPMENT.md) - Development guide

### Common Questions

**Q: Can I use this offline?**
A: The application works locally but requires internet for optional OpenAI features.

**Q: How do I update my base resume?**
A: Upload a new resume - the system will use the latest one.

**Q: Can I undo a generated resume?**
A: All resumes are saved. You can download any version from the history.

**Q: Can I export to PDF instead of DOCX?**
A: Currently exports DOCX. PDF export coming in a future version.

**Q: How accurate is the match score?**
A: Based on keyword matching and semantic similarity. Use as a guide, not absolute.

---

## Uninstalling

### Remove Backend
```bash
cd backend
deactivate  # Deactivate virtual environment
cd ..
rm -rf backend/venv  # Remove virtual environment
```

### Remove Frontend
```bash
cd frontend
npm uninstall  # Optional
cd ..
rm -rf frontend/node_modules
```

---

## Getting Help

If you encounter issues:

1. **Check Troubleshooting section** above
2. **Review error messages** carefully
3. **Check browser console** (F12 → Console tab)
4. **Check backend logs** in terminal
5. **Try with simpler input** to isolate issues

---

## Performance Expectations

### Processing Times
- Resume upload: < 2 seconds
- Job analysis: 2-5 seconds
- Match calculation: 1-3 seconds
- Resume generation: 3-8 seconds

Times may vary based on:
- File size and complexity
- Job description length
- System performance
- Network conditions

---

**Ready to tailor your resumes? Start with Step 2 above! 🚀**

For detailed information, see [README.md](README.md)
For development, see [DEVELOPMENT.md](DEVELOPMENT.md)
For quick reference, see [QUICKSTART.md](QUICKSTART.md)
