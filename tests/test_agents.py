"""Tests for agent functionality."""
import pytest
from agents import TechnologyAgent, OrganizationAgent, ResearchAgent
from decimal import Decimal


@pytest.fixture
def sample_employee():
    """Sample employee data for testing."""
    return {
        "id": "test-employee-id",
        "name": "Test Employee",
        "email": "test@example.com",
        "department": "Engineering",
        "current_position": "Software Engineer",
        "skills": [
            {"name": "Python", "level": "expert", "years": 5},
            {"name": "Machine Learning", "level": "advanced", "years": 3},
        ],
        "annual_reviews": [
            {"year": 2024, "rating": 4.5, "feedback": "Excellent performance"}
        ]
    }


@pytest.fixture
def sample_tech_position():
    """Sample technology position."""
    return {
        "id": "test-position-id",
        "title": "Senior ML Engineer",
        "department": "Engineering",
        "domain": "technology",
        "required_skills": [
            {"name": "Python", "level": "expert", "years": 4},
            {"name": "Machine Learning", "level": "advanced", "years": 3},
        ],
        "description": "Lead ML projects",
        "status": "open"
    }


def test_technology_agent_initialization():
    """Test that technology agent initializes correctly."""
    agent = TechnologyAgent()
    assert agent.get_agent_type() == "technology"
    assert agent.client is not None


def test_organization_agent_initialization():
    """Test that organization agent initializes correctly."""
    agent = OrganizationAgent()
    assert agent.get_agent_type() == "organization"
    assert agent.client is not None


def test_research_agent_initialization():
    """Test that research agent initializes correctly."""
    agent = ResearchAgent()
    assert agent.get_agent_type() == "research"
    assert agent.client is not None


def test_skill_match_calculation(sample_employee, sample_tech_position):
    """Test skill matching algorithm."""
    agent = TechnologyAgent()
    
    score = agent.calculate_skill_match(
        sample_employee["skills"],
        sample_tech_position["required_skills"]
    )
    
    assert isinstance(score, float)
    assert 0.0 <= score <= 1.0
    # Should have high match since skills align well
    assert score > 0.7


def test_skill_match_no_match():
    """Test skill matching with no matching skills."""
    agent = TechnologyAgent()
    
    employee_skills = [
        {"name": "Java", "level": "beginner", "years": 1}
    ]
    
    required_skills = [
        {"name": "Python", "level": "expert", "years": 5}
    ]
    
    score = agent.calculate_skill_match(employee_skills, required_skills)
    
    assert isinstance(score, float)
    assert score < 0.3  # Should be low match


def test_format_employee_profile(sample_employee):
    """Test employee profile formatting."""
    agent = TechnologyAgent()
    profile = agent.format_employee_profile(sample_employee)
    
    assert "Test Employee" in profile
    assert "Python" in profile
    assert "expert" in profile
    assert "Machine Learning" in profile


def test_format_positions(sample_tech_position):
    """Test position formatting."""
    agent = TechnologyAgent()
    formatted = agent.format_positions([sample_tech_position])
    
    assert "Senior ML Engineer" in formatted
    assert "Python" in formatted
    assert "Machine Learning" in formatted


def test_system_prompt_generation(sample_tech_position):
    """Test that system prompts are generated correctly."""
    tech_agent = TechnologyAgent()
    org_agent = OrganizationAgent()
    research_agent = ResearchAgent()
    
    tech_prompt = tech_agent.get_system_prompt([sample_tech_position])
    org_prompt = org_agent.get_system_prompt([sample_tech_position])
    research_prompt = research_agent.get_system_prompt([sample_tech_position])
    
    # Each should have unique content
    assert "technology" in tech_prompt.lower() or "technical" in tech_prompt.lower()
    assert "organization" in org_prompt.lower() or "leadership" in org_prompt.lower()
    assert "research" in research_prompt.lower()
    
    # All should include position information
    assert "Senior ML Engineer" in tech_prompt


def test_recommend_positions_structure(sample_employee, sample_tech_position):
    """Test that recommendations have correct structure."""
    agent = TechnologyAgent()
    
    # Note: This will make actual API calls to Cohere
    # In production, you'd want to mock this
    recommendations = agent.recommend_positions(
        sample_employee,
        [sample_tech_position]
    )
    
    assert len(recommendations) == 1
    rec = recommendations[0]
    
    # Check structure
    assert "employee_id" in rec
    assert "position_id" in rec
    assert "agent_type" in rec
    assert "analysis" in rec
    assert "match_score" in rec
    assert "status" in rec
    
    # Check values
    assert rec["employee_id"] == sample_employee["id"]
    assert rec["position_id"] == sample_tech_position["id"]
    assert rec["agent_type"] == "technology"
    assert isinstance(rec["match_score"], Decimal)
    assert 0 <= rec["match_score"] <= 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
