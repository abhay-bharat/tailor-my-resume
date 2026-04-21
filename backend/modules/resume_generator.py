"""
Module to generate tailored resumes based on job descriptions
"""
import re
from typing import Dict, Any, List, Tuple
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import shutil
import os


class ResumeGenerator:
    """Generate tailored resumes from base resume and job requirements"""
    
    def __init__(self, base_resume_path: str):
        """
        Initialize with a base resume template
        
        Args:
            base_resume_path: Path to the base resume DOCX file
        """
        self.base_resume_path = base_resume_path
        self.doc = None
        if os.path.exists(base_resume_path):
            self.doc = Document(base_resume_path)
    
    def generate_tailored_resume(self, base_resume_data: Dict[str, Any],
                               job_data: Dict[str, Any],
                               output_path: str) -> str:
        """
        Generate a new resume tailored to job description
        
        Args:
            base_resume_data: Parsed base resume data
            job_data: Analyzed job description data
            output_path: Path where to save the tailored resume
            
        Returns:
            Path to the generated resume
        """
        
        if self.doc is None:
            # Create from scratch if no template
            self.doc = Document()
        else:
            # Copy the template to preserve formatting
            shutil.copy(self.base_resume_path, output_path)
            self.doc = Document(output_path)
        
        # Generate tailored content
        tailored_summary = self._generate_tailored_summary(
            base_resume_data.get('summary', []),
            job_data
        )
        
        tailored_experience = self._generate_tailored_experience(
            base_resume_data.get('experience', []),
            job_data
        )
        
        tailored_skills = self._generate_tailored_skills(
            base_resume_data.get('skills', []),
            job_data
        )
        
        # Update or create sections
        self._update_or_create_section(self.doc, 'summary', tailored_summary, 
                                      is_paragraph=True)
        self._update_or_create_section(self.doc, 'experience', tailored_experience,
                                      is_paragraph=False)
        self._update_or_create_section(self.doc, 'skills', tailored_skills,
                                      is_paragraph=False)
        
        # Save the document
        self.doc.save(output_path)
        return output_path
    
    def _generate_tailored_summary(self, base_summary: List[str],
                                  job_data: Dict[str, Any]) -> str:
        """Generate a tailored professional summary"""
        
        if not base_summary:
            base_summary_text = ""
        else:
            base_summary_text = ' '.join(base_summary)
        
        # Extract key skills and focus areas from job
        job_skills = job_data.get('skills', [])[:5]  # Top 5 skills
        job_title_keywords = self._extract_job_title_keywords(job_data.get('raw_text', ''))
        
        # Create a tailored summary
        tailored_summary = f"""
        {base_summary_text}
        Specialized expertise in {', '.join(job_skills[:3])}. 
        Proven track record in {job_title_keywords}.
        Expertise encompasses full-stack development with focus on {job_skills[-1] if job_skills else 'modern technologies'}.
        """.strip()
        
        return tailored_summary
    
    def _generate_tailored_experience(self, base_experience: List[Dict],
                                     job_data: Dict[str, Any]) -> List[str]:
        """Generate tailored experience bullet points"""
        
        tailored_bullets = []
        job_skills = set(s.lower() for s in job_data.get('skills', []))
        job_keywords = set(w.lower() for w in job_data.get('key_technologies', []))
        
        for experience in base_experience:
            if not experience:
                continue
            
            title = experience.get('title', '')
            description = experience.get('description', '')
            
            # Highlight aspects relevant to the job
            tailored_description = self._highlight_relevant_experience(
                description,
                job_skills,
                job_keywords
            )
            
            if tailored_description:
                bullet = f"• {tailored_description}"
                tailored_bullets.append(bullet)
        
        return tailored_bullets
    
    def _generate_tailored_skills(self, base_skills: List[str],
                                 job_data: Dict[str, Any]) -> List[str]:
        """Generate tailored skills list"""
        
        job_skills = job_data.get('skills', [])
        found_skills = []
        
        # Match base skills to job skills
        base_skills_lower = [s.lower() for s in base_skills]
        
        for job_skill in job_skills:
            job_skill_lower = job_skill.lower()
            # Add matched skills first
            for base_skill in base_skills:
                if job_skill_lower in base_skill.lower() or base_skill.lower() in job_skill_lower:
                    if base_skill not in found_skills:
                        found_skills.append(base_skill)
                    break
        
        # Add remaining base skills that match general categories
        for skill in base_skills:
            if skill not in found_skills and len(found_skills) < 15:
                found_skills.append(skill)
        
        return found_skills[:15]  # Limit to 15 skills
    
    def _highlight_relevant_experience(self, description: str,
                                      job_skills: set,
                                      job_keywords: set) -> str:
        """Highlight experience points relevant to job"""
        
        description_lower = description.lower()
        
        # Check relevance
        skill_matches = sum(1 for skill in job_skills if skill in description_lower)
        keyword_matches = sum(1 for kw in job_keywords if kw.lower() in description_lower)
        
        relevance_score = skill_matches + keyword_matches
        
        # If highly relevant, include it
        if relevance_score >= 2 or not job_skills:
            # Try to make it more specific
            return self._enhance_action_verb(description.strip())
        
        return ""
    
    def _enhance_action_verb(self, description: str) -> str:
        """Enhance experience with stronger action verbs"""
        
        weak_verbs = {
            'worked': 'Led',
            'helped': 'Spearheaded',
            'did': 'Engineered',
            'was': 'Served as',
            'made': 'Architected',
            'used': 'Leveraged',
            'created': 'Developed',
            'handled': 'Managed',
            'involved': 'Executed'
        }
        
        description_lower = description.lower()
        for weak, strong in weak_verbs.items():
            if weak in description_lower:
                pattern = re.compile(weak, re.IGNORECASE)
                description = pattern.sub(strong, description, count=1)
                break
        
        return description
    
    def _extract_job_title_keywords(self, job_text: str) -> str:
        """Extract main job title keywords"""
        
        job_title_keywords = [
            'full-stack development', 'backend development', 'frontend development',
            'cloud architecture', 'database design', 'system design',
            'API development', 'microservices', 'web development'
        ]
        
        for keyword in job_title_keywords:
            if keyword.lower() in job_text.lower():
                return keyword
        
        return "software development"
    
    def _update_or_create_section(self, doc: Document, section_name: str,
                                 content: Any, is_paragraph: bool = True) -> None:
        """Update or create a section in the document"""
        
        # Find the section heading
        section_heading = None
        section_index = None
        
        for i, para in enumerate(doc.paragraphs):
            if section_name.lower() in para.text.lower():
                section_heading = para
                section_index = i
                break
        
        if section_index is None:
            # Create new section if it doesn't exist
            self._create_new_section(doc, section_name, content, is_paragraph)
        else:
            # Update existing section
            self._replace_section_content(doc, section_index, content, is_paragraph)
    
    def _replace_section_content(self, doc: Document, section_index: int,
                                content: Any, is_paragraph: bool) -> None:
        """Replace content in an existing section"""
        
        # Remove old content until next section heading
        idx = section_index + 1
        while idx < len(doc.paragraphs):
            para = doc.paragraphs[idx]
            # Stop if we hit another section heading
            if para.style.name.startswith('Heading'):
                break
            if not para.text.strip() or not para.text[0].isupper():
                # Likely a content paragraph
                _remove_paragraph(para)
            else:
                break
            idx += 1
        
        # Add new content
        if is_paragraph:
            p = doc.paragraphs[section_index]._element.addnext(
                doc.add_paragraph(content)._element
            )
        else:
            for item in content:
                doc.add_paragraph(item, style='List Bullet')
    
    def _create_new_section(self, doc: Document, section_name: str,
                           content: Any, is_paragraph: bool) -> None:
        """Create a new section in the document"""
        
        # Add section heading
        heading = doc.add_paragraph()
        heading_run = heading.add_run(section_name.title() + ':')
        heading_run.bold = True
        heading_run.font.size = Pt(11)
        
        # Add content
        if is_paragraph:
            doc.add_paragraph(content)
        else:
            for item in content:
                doc.add_paragraph(item, style='List Bullet')


def _remove_paragraph(paragraph):
    """Remove a paragraph from document"""
    p = paragraph._element
    p.getparent().remove(p)
