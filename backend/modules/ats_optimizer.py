"""
Module to optimize resumes for ATS (Applicant Tracking System) scores
"""
import re
from typing import Dict, Any, List


class ATSOptimizer:
    """Optimize resumes for better ATS scores"""
    
    def __init__(self):
        """Initialize ATS optimizer with common ATS keywords and rules"""
        
        # Keywords that boost ATS scores
        self.power_keywords = [
            'achieved', 'improved', 'increased', 'enhanced', 'optimized',
            'developed', 'implemented', 'designed', 'managed', 'led',
            'coordinated', 'initiated', 'spearheaded', 'streamlined',
            'facilitated', 'executed', 'accelerated', 'generated', 'produced',
            'established', 'created', 'delivered', 'reduced', 'maximized'
        ]
        
        # Formatting that ATS systems prefer
        self.formatting_rules = {
            'font': ['Calibri', 'Arial', 'Times New Roman', 'Helvetica'],
            'avoid_pdf': False,  # DOCX is better for ATS
            'avoid_images': True,
            'avoid_tables': False,  # Modern ATS can handle tables
            'avoid_headers_footers': True,
            'simple_formatting': True
        }
        
        # Keywords by category for matching
        self.keyword_categories = {
            'hard_skills': [],
            'soft_skills': [],
            'technical_keywords': [],
            'action_verbs': self.power_keywords
        }
    
    def optimize(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        Optimize resume content for better ATS compatibility
        
        Args:
            resume_text: Full resume text content
            job_description: Job description to optimize against
            
        Returns:
            Dictionary with optimization suggestions and score
        """
        
        ats_score = 0
        suggestions = []
        rating_details = {}
        
        # Extract keywords from job description
        jd_keywords = self._extract_keywords(job_description)
        
        # Check keyword match
        keyword_score, missing_keywords = self._check_keyword_match(
            resume_text, jd_keywords
        )
        ats_score += keyword_score * 0.40  # 40% weight
        rating_details['keyword_match'] = keyword_score
        
        if missing_keywords:
            suggestions.append({
                'type': 'missing_keywords',
                'items': missing_keywords[:10],
                'priority': 'high'
            })
        
        # Check formatting
        format_score, format_issues = self._check_formatting(resume_text)
        ats_score += format_score * 0.20  # 20% weight
        rating_details['formatting'] = format_score
        
        if format_issues:
            for issue in format_issues:
                suggestions.append({
                    'type': 'formatting',
                    'issue': issue,
                    'priority': 'medium'
                })
        
        # Check power words usage
        power_word_score = self._check_power_words(resume_text)
        ats_score += power_word_score * 0.20  # 20% weight
        rating_details['power_words'] = power_word_score
        
        # Check section structure
        structure_score, structure_issues = self._check_structure(resume_text)
        ats_score += structure_score * 0.20  # 20% weight
        rating_details['structure'] = structure_score
        
        if structure_issues:
            for issue in structure_issues:
                suggestions.append({
                    'type': 'structure',
                    'issue': issue,
                    'priority': 'medium'
                })
        
        return {
            'ats_score': min(round(ats_score), 100),
            'rating_details': rating_details,
            'suggestions': suggestions,
            'matched_keywords': list(set(jd_keywords) & set(self._extract_keywords(resume_text))),
            'missing_keywords': missing_keywords[:15]
        }
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract important keywords from text"""
        
        # Remove special characters and extra spaces
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        
        # Extract specific technical keywords
        technical_keywords = [
            'python', 'javascript', 'java', 'c++', 'react', 'node',
            'sql', 'mongodb', 'aws', 'docker', 'kubernetes', 'api',
            'rest', 'graphql', 'ci/cd', 'agile', 'html', 'css',
            'typescript', 'angular', 'vue', 'django', 'flask',
            'postgresql', 'mysql', 'redis', 'elasticsearch'
        ]
        
        keywords = []
        words = text.split()
        
        # Find technical keywords
        for keyword in technical_keywords:
            if keyword in text:
                keywords.append(keyword)
        
        # Extract n-grams (2-3 word phrases)
        for i in range(len(words) - 1):
            bigram = f"{words[i]} {words[i+1]}"
            if len(bigram) > 5 and len(bigram) < 30:
                keywords.append(bigram)
        
        return list(set(keywords))
    
    def _check_keyword_match(self, resume_text: str, jd_keywords: List[str]) -> tuple:
        """Check how many JD keywords are in resume"""
        
        resume_lower = resume_text.lower()
        matched_keywords = []
        missing_keywords = []
        
        for keyword in jd_keywords:
            if keyword.lower() in resume_lower:
                matched_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)
        
        match_percentage = (len(matched_keywords) / max(len(jd_keywords), 1)) * 100
        
        return match_percentage, missing_keywords
    
    def _check_formatting(self, text: str) -> tuple:
        """Check if resume has good ATS formatting"""
        
        score = 100
        issues = []
        
        # Check for multiple spaces (indicates formatting issues)
        if '  ' in text:
            score -= 10
            issues.append("Multiple spaces found - use single spaces")
        
        # Check for special characters that ATS might struggle with
        special_chars = re.findall(r'[©®™§¶†‡]', text)
        if special_chars:
            score -= 15
            issues.append("Special symbols found - use standard ASCII characters")
        
        # Check for odd characters/symbols
        if re.search(r'[\x00-\x08\x0B\x0C\x0E-\x1F]', text):
            score -= 10
            issues.append("Strange characters detected - clean up text")
        
        # Check for line breaks
        line_count = text.count('\n')
        if line_count > 100:
            score -= 5
            issues.append("Excessive line breaks - may confuse ATS parsing")
        
        # Check font consistency patterns
        if re.search(r'(\d+)(\w+)', text):  # Numbers very close to words
            score -= 5
            issues.append("Numbers and text too close - add spaces for clarity")
        
        return max(score, 0), issues
    
    def _check_power_words(self, text: str) -> float:
        """Check usage of power action verbs"""
        
        text_lower = text.lower()
        power_word_count = 0
        
        for word in self.power_keywords:
            if word in text_lower:
                # Count occurrences
                power_word_count += text_lower.count(word)
        
        # Ideal is 15-20 power words
        if power_word_count >= 15:
            return 100
        elif power_word_count >= 10:
            return 85
        elif power_word_count >= 5:
            return 70
        elif power_word_count > 0:
            return 50
        else:
            return 0
    
    def _check_structure(self, text: str) -> tuple:
        """Check if resume has proper structure"""
        
        score = 100
        issues = []
        
        required_sections = [
            'contact', 'summary', 'experience', 'skills',
            'education', 'certification'
        ]
        
        text_lower = text.lower()
        found_sections = 0
        
        for section in required_sections:
            if section in text_lower:
                found_sections += 1
            else:
                # Check for aliases
                aliases = {
                    'contact': ['phone', 'email', 'linkedin'],
                    'summary': ['objective', 'professional summary', 'profile'],
                    'experience': ['work experience', 'employment'],
                    'skills': ['technical skills', 'core competencies'],
                    'education': ['degree', 'university', 'college'],
                    'certification': ['certified', 'certifications', 'credentials']
                }
                
                if section in aliases:
                    if any(alias in text_lower for alias in aliases[section]):
                        found_sections += 1
        
        # Calculate section score
        section_coverage = (found_sections / len(required_sections)) * 100
        
        if section_coverage < 50:
            score -= 30
            issues.append("Missing key resume sections")
        
        # Check for bullet points in experience
        if '•' not in text and '-' not in text[text.find('experience'):]:
            score -= 15
            issues.append("Use bullet points for experience descriptions")
        
        # Check line length (should be reasonable)
        lines = text.split('\n')
        very_long_lines = [l for l in lines if len(l) > 120]
        if len(very_long_lines) > 5:
            score -= 10
            issues.append("Some lines are very long - break them for readability")
        
        return max(min(score, 100), 0), issues
    
    def generate_optimization_suggestions(self, parsed_resume: Dict[str, Any],
                                        job_data: Dict[str, Any],
                                        ats_report: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate specific suggestions to improve resume
        
        Args:
            parsed_resume: Parsed resume data
            job_data: Analyzed job data
            ats_report: ATS optimization report
            
        Returns:
            Detailed suggestions for improvement
        """
        
        recommendations = {
            'high_priority': [],
            'medium_priority': [],
            'low_priority': [],
            'optimization_opportunities': []
        }
        
        # High priority: Missing critical keywords
        missing = ats_report.get('missing_keywords', [])
        if missing[:5]:
            recommendations['high_priority'].append({
                'suggestion': f'Add these critical keywords: {", ".join(missing[:5])}',
                'impact': 'HIGH',
                'reason': 'These are key technical terms mentioned in the job description'
            })
        
        # Medium priority: Formatting issues
        format_issues = [s for s in ats_report.get('suggestions', [])
                        if s.get('type') == 'formatting']
        if format_issues:
            recommendations['medium_priority'].extend([
                {
                    'suggestion': issue['issue'],
                    'impact': 'MEDIUM',
                    'reason': 'Better formatting improves ATS parsing'
                }
                for issue in format_issues
            ])
        
        # Low priority: Style improvements
        if ats_report.get('ats_score', 0) < 80:
            recommendations['low_priority'].append({
                'suggestion': 'Expand your professional summary to include more relevant context',
                'impact': 'LOW',
                'reason': 'Strong summary helps both ATS and recruiters'
            })
        
        return recommendations
