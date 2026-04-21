"""
Module to parse and extract information from resume files
"""
import re
import PyPDF2
from docx import Document
from typing import Dict, List, Any


class ResumeParser:
    """Parse resume content from PDF or DOCX files"""
    
    def __init__(self):
        self.sections = {
            'contact': [],
            'summary': [],
            'skills': [],
            'experience': [],
            'education': [],
            'certifications': [],
            'projects': [],
            'raw_text': ''
        }
    
    def parse_file(self, file_path: str) -> Dict[str, Any]:
        """
        Parse a resume file and extract structured content
        
        Args:
            file_path: Path to the resume file (PDF or DOCX)
            
        Returns:
            Dictionary containing parsed resume sections
        """
        if file_path.endswith('.pdf'):
            text = self._extract_from_pdf(file_path)
        elif file_path.endswith('.docx'):
            text = self._extract_from_docx(file_path)
        elif file_path.endswith('.txt'):
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            raise ValueError(f"Unsupported file format: {file_path}")
        
        self.sections['raw_text'] = text
        self._extract_sections(text)
        return self.sections
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
        return text
    
    def _extract_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file"""
        text = ""
        try:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
        return text
    
    def _extract_sections(self, text: str) -> None:
        """Extract different sections from resume text"""
        text_lower = text.lower()
        
        # Extract contact info (emails, phone numbers)
        self.sections['contact'] = self._extract_contact_info(text)
        
        # Extract skills
        self.sections['skills'] = self._extract_skills(text)
        
        # Extract experience (job titles, companies)
        self.sections['experience'] = self._extract_experience(text)
        
        # Extract education
        self.sections['education'] = self._extract_education(text)
        
        # Extract summary/objective
        self.sections['summary'] = self._extract_summary(text)
    
    def _extract_contact_info(self, text: str) -> List[str]:
        """Extract contact information"""
        contact = []
        
        # Email pattern
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        contact.extend(emails)
        
        # Phone pattern
        phones = re.findall(r'\+?1?\d{9,15}', text)
        contact.extend(phones[:2])  # Limit to 2 phone numbers
        
        return list(set(contact))
    
    def _extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume"""
        skills = []
        
        # Common skill indicators
        skill_keywords = [
            'proficient in', 'skilled in', 'expertise in', 'experienced with',
            'knowledge of', 'familiar with', 'programming', 'languages',
            'tools', 'technologies', 'frameworks', 'platforms'
        ]
        
        # Find sections with skill keywords
        text_lower = text.lower()
        lines = text.split('\n')
        
        in_skills_section = False
        for line in lines:
            line_lower = line.lower()
            
            # Check if we're entering a skills section
            if any(keyword in line_lower for keyword in ['skills:', 'technical skills:', 'competencies:', 'expertise:']):
                in_skills_section = True
                continue
            
            # Check if we're leaving the skills section (entering another section)
            if in_skills_section and any(keyword in line_lower for keyword in 
                                        ['experience:', 'education:', 'projects:', 'certifications:', 'summary:']):
                in_skills_section = False
            
            # Extract skills from current line if in skills section
            if in_skills_section and line.strip():
                # Split by common delimiters
                items = re.split(r'[,•·\-|]', line)
                for item in items:
                    cleaned = item.strip()
                    if len(cleaned) > 2 and len(cleaned) < 50:
                        skills.append(cleaned)
        
        return list(set(skills))
    
    def _extract_experience(self, text: str) -> List[Dict[str, str]]:
        """Extract work experience from resume"""
        experience = []
        
        # Look for job titles and companies
        text_lower = text.lower()
        lines = text.split('\n')
        
        in_experience_section = False
        current_job = {}
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in ['experience:', 'work experience:', 'professional experience:']):
                in_experience_section = True
                continue
            
            if in_experience_section and any(keyword in line_lower for keyword in 
                                            ['education:', 'skills:', 'projects:', 'certifications:']):
                in_experience_section = False
                if current_job:
                    experience.append(current_job)
                    current_job = {}
            
            if in_experience_section and line.strip():
                # Try to detect job title and company patterns
                if any(pattern in line_lower for pattern in ['developer', 'engineer', 'manager', 'analyst', 'designer', 'lead', 'architect']):
                    if current_job:
                        experience.append(current_job)
                    current_job = {'title': line.strip(), 'description': ''}
                elif current_job and line.strip():
                    current_job['description'] += ' ' + line.strip()
        
        if current_job and in_experience_section:
            experience.append(current_job)
        
        return experience
    
    def _extract_education(self, text: str) -> List[Dict[str, str]]:
        """Extract education from resume"""
        education = []
        
        # Look for degree patterns
        degree_patterns = [
            r'(Bachelor|Master|Double|B\.?S\.?|M\.?S\.?|B\.?A\.?|M\.?A\.?|PhD|B\.?Tech|M\.?Tech|MBA)\s+(?:in|of)\s+([^,\n]+)',
            r'(Bachelor|Master|Double|B\.?S\.?|M\.?S\.?|B\.?A\.?|M\.?A\.?|PhD|B\.?Tech|M\.?Tech|MBA)\s+([^,\n]+)'
        ]
        
        for pattern in degree_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                education.append({
                    'degree': match.group(1),
                    'field': match.group(2) if len(match.groups()) > 1 else 'General'
                })
        
        return education
    
    def _extract_summary(self, text: str) -> List[str]:
        """Extract professional summary or objective"""
        summary = []
        lines = text.split('\n')
        
        in_summary = False
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in ['summary:', 'objective:', 'professional summary:', 'profile:']):
                in_summary = True
                continue
            
            if in_summary and any(keyword in line_lower for keyword in 
                                 ['experience:', 'education:', 'skills:', 'projects:']):
                break
            
            if in_summary and line.strip():
                summary.append(line.strip())
        
        return summary
