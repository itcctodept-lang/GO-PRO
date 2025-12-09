import cohere
from typing import Dict, Any, List
from abc import ABC, abstractmethod
from config import get_settings
from models import RecommendationAnalysis
from decimal import Decimal
import json
import re


class BaseAgent(ABC):
    """Base class for all recommendation agents."""
    
    def __init__(self):
        settings = get_settings()
        self.client = cohere.Client(settings.cohere_api_key)
        self.agent_type = self.get_agent_type()
    
    @abstractmethod
    def get_agent_type(self) -> str:
        """Return the agent type (technology, organization, research)."""
        pass
    
    @abstractmethod
    def get_system_prompt(self, positions: List[Dict[str, Any]]) -> str:
        """Generate system prompt with position listings."""
        pass
    
    def format_employee_profile(self, employee: Dict[str, Any]) -> str:
        """Format employee data into a readable profile."""
        skills_text = "\n".join([
            f"  - {skill['name']}: {skill['level']} ({skill['years']} years)"
            for skill in employee.get("skills", [])
        ])
        
        reviews_text = "\n".join([
            f"  - {review['year']}: Rating {review['rating']}/5.0 - {review['feedback']}"
            for review in employee.get("annual_reviews", [])
        ])
        
        profile = f"""
EMPLOYEE PROFILE:
Name: {employee['name']}
Email: {employee['email']}
Department: {employee.get('department', 'N/A')}
Current Position: {employee.get('current_position', 'N/A')}
Hire Date: {employee.get('hire_date', 'N/A')}

SKILLS:
{skills_text if skills_text else '  None listed'}

ANNUAL REVIEWS:
{reviews_text if reviews_text else '  No reviews available'}
"""
        return profile.strip()
    
    def format_positions(self, positions: List[Dict[str, Any]]) -> str:
        """Format positions into a readable list."""
        if not positions:
            return "No open positions available in this domain."
        
        formatted = []
        for idx, pos in enumerate(positions, 1):
            skills_text = ", ".join([
                f"{skill['name']} ({skill['level']}, {skill['years']}+ years)"
                for skill in pos.get("required_skills", [])
            ])
            
            formatted.append(f"""
Position {idx}:
ID: {pos['id']}
Title: {pos['title']}
Department: {pos.get('department', 'N/A')}
Required Skills: {skills_text if skills_text else 'Not specified'}
Description: {pos.get('description', 'No description available')}
""")
        
        return "\n---\n".join(formatted)
    
    def calculate_skill_match(self, employee_skills: List[Dict], required_skills: List[Dict]) -> float:
        """Calculate a simple skill match score."""
        if not required_skills:
            return 0.5
        
        employee_skill_map = {
            skill['name'].lower(): skill 
            for skill in employee_skills
        }
        
        level_scores = {
            'beginner': 1,
            'intermediate': 2,
            'advanced': 3,
            'expert': 4
        }
        
        total_score = 0
        max_score = 0
        
        for req_skill in required_skills:
            req_name = req_skill['name'].lower()
            req_level = level_scores.get(req_skill.get('level', 'intermediate').lower(), 2)
            req_years = req_skill.get('years', 0)
            
            max_score += req_level + (req_years / 2)
            
            if req_name in employee_skill_map:
                emp_skill = employee_skill_map[req_name]
                emp_level = level_scores.get(emp_skill.get('level', 'beginner').lower(), 1)
                emp_years = emp_skill.get('years', 0)
                
                # Score based on level match and years
                level_match = min(emp_level / req_level, 1.0) * req_level
                years_match = min(emp_years / max(req_years, 1), 1.0) * (req_years / 2)
                
                total_score += level_match + years_match
        
        return min(total_score / max_score, 1.0) if max_score > 0 else 0.0
    
    def analyze_match(
        self,
        employee: Dict[str, Any],
        position: Dict[str, Any]
    ) -> tuple[RecommendationAnalysis, Decimal]:
        """
        Use Cohere to analyze the match between employee and position.
        Returns (analysis, match_score).
        """
        system_prompt = self.get_system_prompt([position])
        user_prompt = self.format_employee_profile(employee)
        
        # Create the analysis prompt
        analysis_prompt = f"""
{system_prompt}

{user_prompt}

Based on the employee profile above, analyze their fit for the position: {position['title']}.

Provide your analysis in the following JSON format:
{{
    "strengths": ["list of 3-5 key strengths that match this position"],
    "gaps": ["list of 2-4 skill or experience gaps"],
    "reasoning": "detailed paragraph explaining why this is or isn't a good match",
    "key_qualifications": ["list of 3-5 specific qualifications that make this a strong match"],
    "development_areas": ["list of 2-3 areas where the employee could develop to be even better suited"]
}}

Respond ONLY with valid JSON, no additional text.
"""
        
        try:
            response = self.client.chat(
                message=analysis_prompt,
                model="command-r-plus",
                temperature=0.3,
            )
            
            # Extract JSON from response
            response_text = response.text.strip()
            
            # Try to find JSON in the response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                response_text = json_match.group(0)
            
            analysis_data = json.loads(response_text)
            analysis = RecommendationAnalysis(**analysis_data)
            
            # Calculate match score
            skill_score = self.calculate_skill_match(
                employee.get('skills', []),
                position.get('required_skills', [])
            )
            
            # Adjust based on review ratings
            avg_rating = 0
            reviews = employee.get('annual_reviews', [])
            if reviews:
                avg_rating = sum(r.get('rating', 0) for r in reviews) / len(reviews)
                rating_boost = (avg_rating - 3.0) / 10.0  # -0.2 to +0.2 adjustment
                skill_score = min(max(skill_score + rating_boost, 0), 1.0)
            
            match_score = Decimal(str(round(skill_score, 2)))
            
            return analysis, match_score
            
        except Exception as e:
            # Fallback analysis if Cohere fails
            print(f"Error in Cohere analysis: {e}")
            fallback_analysis = RecommendationAnalysis(
                strengths=["Analysis pending - please review manually"],
                gaps=["Unable to generate automated analysis"],
                reasoning=f"Automated analysis failed: {str(e)}. Manual review recommended.",
                key_qualifications=["Pending manual review"],
                development_areas=["Pending manual review"]
            )
            
            skill_score = self.calculate_skill_match(
                employee.get('skills', []),
                position.get('required_skills', [])
            )
            
            return fallback_analysis, Decimal(str(round(skill_score, 2)))
    
    def recommend_positions(
        self,
        employee: Dict[str, Any],
        positions: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Analyze employee against all positions and return recommendations.
        Returns list of recommendation dictionaries ready for database insertion.
        """
        recommendations = []
        
        for position in positions:
            analysis, match_score = self.analyze_match(employee, position)
            
            recommendation = {
                "employee_id": employee["id"],
                "position_id": position["id"],
                "agent_type": self.agent_type,
                "analysis": analysis.model_dump(),
                "match_score": match_score,
                "status": "pending"
            }
            
            recommendations.append(recommendation)
        
        # Sort by match score descending
        recommendations.sort(key=lambda x: x["match_score"], reverse=True)
        
        return recommendations
