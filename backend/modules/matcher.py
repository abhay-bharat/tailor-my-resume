"""
Module to match and score resumes against job descriptions
"""
from typing import Dict, Any, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


class ResumeMatcher:
    """Match resume skills/experience against job requirements"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            ngram_range=(1, 2),
            max_features=5000
        )
    
    def calculate_match_score(self, resume_data: Dict[str, Any], job_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate how well a resume matches a job description
        
        Args:
            resume_data: Parsed resume data
            job_data: Analyzed job description data
            
        Returns:
            Dictionary with overall score and detailed breakdowns
        """
        
        # Calculate individual match scores
        skills_score = self._match_skills(resume_data.get('skills', []), job_data.get('skills', []))
        experience_score = self._match_experience(resume_data.get('experience', []), job_data)
        education_score = self._match_education(resume_data.get('education', []), job_data)
        technical_score = self._match_technical_requirements(
            resume_data.get('raw_text', ''),
            job_data.get('key_technologies', [])
        )
        soft_skills_score = self._match_soft_skills(
            resume_data.get('raw_text', ''),
            job_data.get('soft_skills', [])
        )
        
        # Calculate weighted overall score
        overall_score = (
            skills_score * 0.35 +
            experience_score * 0.25 +
            technical_score * 0.25 +
            education_score * 0.10 +
            soft_skills_score * 0.05
        )
        
        return {
            'overall_score': round(overall_score, 2),
            'skills_match': round(skills_score, 2),
            'experience_match': round(experience_score, 2),
            'technical_match': round(technical_score, 2),
            'education_match': round(education_score, 2),
            'soft_skills_match': round(soft_skills_score, 2),
            'missing_skills': self._identify_missing_skills(
                resume_data.get('skills', []),
                job_data.get('skills', [])
            ),
            'matched_skills': self._identify_matched_skills(
                resume_data.get('skills', []),
                job_data.get('skills', [])
            )
        }
    
    def _match_skills(self, resume_skills: list, job_skills: list) -> float:
        """Match resume skills against job requirements"""
        if not job_skills:
            return 100.0
        
        resume_skills_lower = [s.lower() for s in resume_skills]
        matched = 0
        
        for job_skill in job_skills:
            job_skill_lower = job_skill.lower()
            
            # Exact match
            if job_skill_lower in resume_skills_lower:
                matched += 1
            # Partial match (e.g., Python vs Django)
            elif any(job_skill_lower in rs or rs in job_skill_lower 
                    for rs in resume_skills_lower):
                matched += 0.7
        
        return (matched / len(job_skills)) * 100
    
    def _match_experience(self, resume_experience: list, job_data: Dict) -> float:
        """Match experience requirements"""
        if not resume_experience:
            return 0.0
        
        # Check if resume has relevant experience
        resume_text = ' '.join(str(exp) for exp in resume_experience).lower()
        job_keywords = job_data.get('skills', []) + job_data.get('key_technologies', [])
        
        matched_keywords = sum(1 for kw in job_keywords 
                              if kw.lower() in resume_text)
        
        relevance_score = (matched_keywords / max(len(job_keywords), 1)) * 100
        
        # Factor in years of experience if available
        experience_years = self._extract_years_from_experience(resume_experience)
        job_exp_level = job_data.get('experience_level', 'mid')
        
        if job_exp_level == 'entry' and experience_years < 3:
            relevance_score *= 1.1
        elif job_exp_level == 'mid' and 3 <= experience_years < 8:
            relevance_score *= 1.1
        elif job_exp_level == 'senior' and experience_years >= 8:
            relevance_score *= 1.1
        
        return min(relevance_score, 100.0)
    
    def _match_education(self, resume_education: list, job_data: Dict) -> float:
        """Match educational requirements"""
        if not resume_education:
            return 40.0  # Some credit for unknown education
        
        score = 0.0
        
        # Check for degree types
        degree_types_map = {
            'bachelor': 60,
            'master': 90,
            'phd': 100,
            'b.s': 60,
            'm.s': 90,
            'b.a': 60,
            'm.a': 90
        }
        
        max_degree_score = 0
        for education in resume_education:
            for degree_key, degree_score in degree_types_map.items():
                if degree_key in str(education).lower():
                    max_degree_score = max(max_degree_score, degree_score)
        
        # Get job description text for field relevance
        job_text = job_data.get('raw_text', '').lower()
        education_fields = [ed.get('field', '') for ed in resume_education if isinstance(ed, dict)]
        education_text = ' '.join(education_fields).lower()
        
        # Check field relevance
        field_match = max_degree_score * 0.7  # Base score for having a degree
        
        # Bonus if field matches job
        relevant_fields = ['computer science', 'engineering', 'technology', 'mathematics', 'physics']
        if any(field in education_text for field in relevant_fields):
            field_match += 30
        
        return min(field_match, 100.0)
    
    def _match_technical_requirements(self, resume_text: str, job_technologies: list) -> float:
        """Match technical requirements using semantic similarity"""
        if not job_technologies:
            return 100.0
        
        matched = sum(1 for tech in job_technologies 
                     if tech.lower() in resume_text.lower())
        
        return (matched / len(job_technologies)) * 100
    
    def _match_soft_skills(self, resume_text: str, job_soft_skills: list) -> float:
        """Match soft skills"""
        if not job_soft_skills:
            return 100.0
        
        resume_lower = resume_text.lower()
        matched = sum(1 for skill in job_soft_skills 
                     if skill.lower() in resume_lower)
        
        return (matched / len(job_soft_skills)) * 100
    
    def _identify_missing_skills(self, resume_skills: list, job_skills: list) -> list:
        """Identify skills mentioned in job but not in resume"""
        resume_skills_lower = [s.lower() for s in resume_skills]
        missing = []
        
        for job_skill in job_skills:
            job_skill_lower = job_skill.lower()
            if not any(job_skill_lower in rs or rs in job_skill_lower 
                      for rs in resume_skills_lower):
                missing.append(job_skill)
        
        return missing
    
    def _identify_matched_skills(self, resume_skills: list, job_skills: list) -> list:
        """Identify skills matched between resume and job"""
        resume_skills_lower = [s.lower() for s in resume_skills]
        matched = []
        
        for job_skill in job_skills:
            job_skill_lower = job_skill.lower()
            if any(job_skill_lower in rs or rs in job_skill_lower 
                  for rs in resume_skills_lower):
                matched.append(job_skill)
        
        return matched
    
    def _extract_years_from_experience(self, experience: list) -> int:
        """Try to extract years of experience from experience data"""
        total_years = 0
        
        for exp in experience:
            exp_text = str(exp).lower()
            # Look for year patterns
            years = re.findall(r'(\d+)\s*(?:years?|yrs?)', exp_text)
            if years:
                total_years += sum(int(y) for y in years)
        
        return total_years if total_years > 0 else 5  # Default assumption
