"""
Module to analyze job descriptions and extract key requirements
"""
import re
import nltk
from typing import Dict, List, Any
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords


class JobAnalyzer:
    """Analyze job descriptions and extract requirements"""
    
    def __init__(self):
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords')
        
        self.stop_words = set(stopwords.words('english'))
    
    def analyze_job_description(self, jd: str) -> Dict[str, Any]:
        """
        Analyze a job description and extract key information
        
        Args:
            jd: Job description text
            
        Returns:
            Dictionary containing extracted job requirements
        """
        return {
            'raw_text': jd,
            'skills': self._extract_skills(jd),
            'responsibilities': self._extract_responsibilities(jd),
            'requirements': self._extract_requirements(jd),
            'qualifications': self._extract_qualifications(jd),
            'experience_level': self._determine_experience_level(jd),
            'key_technologies': self._extract_technologies(jd),
            'soft_skills': self._extract_soft_skills(jd),
            'seniority': self._extract_seniority(jd)
        }
    
    def _extract_skills(self, text: str) -> List[str]:
        """Extract technical skills required"""
        skills = []
        
        # Common technical skill keywords
        tech_keywords = [
            'python', 'javascript', 'java', 'c++', 'c#', 'swift', 'kotlin', 'php', 'ruby',
            'golang', 'rust', 'typescript', 'scala', 'r', 'matlab',
            'react', 'vue', 'angular', 'svelte', 'express', 'django', 'flask', 'fastapi',
            'sql', 'mongodb', 'postgresql', 'mysql', 'dynamodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'gitlab', 'github',
            'git', 'linux', 'unix', 'windows', 'macos',
            'html', 'css', 'scss', 'sass', 'json', 'xml', 'yaml',
            'rest', 'graphql', 'soap', 'websocket',
            'machine learning', 'deep learning', 'nlp', 'ai', 'tensorflow', 'pytorch',
            'pandas', 'numpy', 'scikit-learn', 'keras',
            'junit', 'pytest', 'mocha', 'jasmine', 'rspec',
            'maven', 'gradle', 'npm', 'pip', 'yarn',
            'agile', 'scrum', 'kanban', 'devops', 'ci/cd', 'tdd', 'bdd'
        ]
        
        text_lower = text.lower()
        words = word_tokenize(text_lower)
        
        for word in words:
            if word in tech_keywords:
                skills.append(word.title())
        
        # Also check for skill patterns
        skill_patterns = [
            r'(?:fluent|proficient|experienced|skilled|strong background)\s+(in|with)\s+([^\.,;]+)',
            r'([^\s]+(?:\s+[^\s]+)?)\s+(?:development|programming|experience)'
        ]
        
        for pattern in skill_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            for match in matches:
                skill = match.group(match.lastindex) if match.lastindex else match.group(1)
                cleaned_skill = re.sub(r'^(in|with)\s+', '', skill.strip())
                if len(cleaned_skill) > 2 and len(cleaned_skill) < 50:
                    skills.append(cleaned_skill.title())
        
        return list(set(skills))
    
    def _extract_responsibilities(self, text: str) -> List[str]:
        """Extract job responsibilities"""
        responsibilities = []
        
        lines = text.split('\n')
        in_responsibilities = False
        
        for line in lines:
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in 
                  ['responsibilities:', 'duties:', 'your role', 'what you will do']):
                in_responsibilities = True
                continue
            
            if in_responsibilities and any(keyword in line_lower for keyword in
                                          ['requirements:', 'qualifications:', 'benefits:', 'about us', 'we are']):
                in_responsibilities = False
            
            if in_responsibilities and (line.strip().startswith('-') or line.strip().startswith('•')):
                responsibility = re.sub(r'^[-•]\s*', '', line.strip())
                if responsibility:
                    responsibilities.append(responsibility)
        
        return responsibilities
    
    def _extract_requirements(self, text: str) -> List[str]:
        """Extract technical requirements"""
        requirements = []
        
        lines = text.split('\n')
        in_requirements = False
        
        for line in lines:
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in
                  ['requirements:', 'must have:', 'required skills', 'technical requirements']):
                in_requirements = True
                continue
            
            if in_requirements and any(keyword in line_lower for keyword in
                                      ['qualifications:', 'nice to have:', 'benefits:', 'about us']):
                in_requirements = False
            
            if in_requirements and (line.strip().startswith('-') or line.strip().startswith('•')):
                requirement = re.sub(r'^[-•]\s*', '', line.strip())
                if requirement:
                    requirements.append(requirement)
        
        return requirements
    
    def _extract_qualifications(self, text: str) -> List[str]:
        """Extract qualifications/nice-to-haves"""
        qualifications = []
        
        lines = text.split('\n')
        in_qualifications = False
        
        for line in lines:
            line_lower = line.lower()
            
            if any(keyword in line_lower for keyword in
                  ['qualifications:', 'nice to have', 'preferred', 'a plus']):
                in_qualifications = True
                continue
            
            if in_qualifications and any(keyword in line_lower for keyword in
                                        ['benefits:', 'about us', 'requirements:', 'compensation']):
                in_qualifications = False
            
            if in_qualifications and (line.strip().startswith('-') or line.strip().startswith('•')):
                qualification = re.sub(r'^[-•]\s*', '', line.strip())
                if qualification:
                    qualifications.append(qualification)
        
        return qualifications
    
    def _extract_technologies(self, text: str) -> List[str]:
        """Extract specific technologies mentioned"""
        technologies = []
        
        tech_list = [
            'React', 'Vue', 'Angular', 'Django', 'Flask', 'FastAPI', 'Express',
            'MongoDB', 'PostgreSQL', 'MySQL', 'Redis', 'Elasticsearch',
            'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins',
            'Python', 'JavaScript', 'Java', 'C++', 'Go', 'Rust', 'TypeScript',
            'Node.js', 'Spring', 'Elasticsearch', 'Kafka', 'RabbitMQ'
        ]
        
        for tech in tech_list:
            if re.search(r'\b' + tech + r'\b', text, re.IGNORECASE):
                technologies.append(tech)
        
        return technologies
    
    def _extract_soft_skills(self, text: str) -> List[str]:
        """Extract soft skills requirements"""
        soft_skills = [
            'communication', 'teamwork', 'leadership', 'problem-solving',
            'critical thinking', 'time management', 'adaptability',
            'attention to detail', 'creativity', 'collaboration',
            'presentation', 'negotiation', 'customer service'
        ]
        
        found_skills = []
        text_lower = text.lower()
        
        for skill in soft_skills:
            if skill in text_lower:
                found_skills.append(skill.title())
        
        return found_skills
    
    def _determine_experience_level(self, text: str) -> str:
        """Determine required experience level"""
        text_lower = text.lower()
        
        experience_patterns = {
            'entry': r'entry.?level|junior|0.3 years|fresh|graduate',
            'mid': r'(?:3.?7|mid.?level|intermediate|5 years)',
            'senior': r'senior|lead|principal|(?:8\+|10\+|7\+) years|expert'
        }
        
        for level, pattern in experience_patterns.items():
            if re.search(pattern, text_lower):
                return level
        
        return 'mid'
    
    def _extract_seniority(self, text: str) -> str:
        """Extract seniority level"""
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['principal', 'director', 'head']):
            return 'Principal/Director'
        elif any(word in text_lower for word in ['senior', 'lead', 'staff']):
            return 'Senior'
        elif any(word in text_lower for word in ['junior', 'entry', 'graduate']):
            return 'Junior'
        else:
            return 'Mid-Level'
