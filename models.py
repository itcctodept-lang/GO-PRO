from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime, date
from decimal import Decimal


class Skill(BaseModel):
    """Skill model with proficiency level."""
    name: str
    level: str  # beginner, intermediate, advanced, expert
    years: int


class AnnualReview(BaseModel):
    """Annual performance review."""
    year: int
    rating: float = Field(ge=0, le=5)
    feedback: str


class EmployeeBase(BaseModel):
    """Base employee model."""
    name: str
    email: EmailStr
    department: Optional[str] = None
    current_position: Optional[str] = None
    hire_date: Optional[date] = None
    skills: List[Skill] = Field(default_factory=list)
    annual_reviews: List[AnnualReview] = Field(default_factory=list)


class Employee(EmployeeBase):
    """Employee model with database fields."""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PositionBase(BaseModel):
    """Base position model."""
    title: str
    department: Optional[str] = None
    domain: str  # technology, organization, research
    required_skills: List[Skill] = Field(default_factory=list)
    description: Optional[str] = None
    status: str = "open"  # open, closed, filled


class Position(PositionBase):
    """Position model with database fields."""
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class RecommendationAnalysis(BaseModel):
    """Structured analysis from AI agent."""
    strengths: List[str] = Field(description="Employee strengths matching the position")
    gaps: List[str] = Field(description="Skill or experience gaps")
    reasoning: str = Field(description="Detailed reasoning for the recommendation")
    key_qualifications: List[str] = Field(description="Key qualifications that make this a good match")
    development_areas: Optional[List[str]] = Field(default=None, description="Areas for development")


class RecommendationBase(BaseModel):
    """Base recommendation model."""
    employee_id: str
    position_id: str
    agent_type: str  # technology, organization, research
    analysis: RecommendationAnalysis
    match_score: Decimal = Field(ge=0, le=1, description="Match score between 0 and 1")
    status: str = "pending"  # pending, accepted, rejected, reviewed


class Recommendation(RecommendationBase):
    """Recommendation model with database fields."""
    id: str
    recommended_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True


class RecommendationRequest(BaseModel):
    """Request to generate recommendations for an employee."""
    employee_id: str
    domains: Optional[List[str]] = Field(
        default=None,
        description="Specific domains to check (technology, organization, research). If None, checks all."
    )


class RecommendationResponse(BaseModel):
    """Response containing recommendations."""
    employee: Employee
    recommendations: List[Recommendation]
    total_recommendations: int
