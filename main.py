from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from database import get_database, Database
from models import (
    Employee,
    Position,
    Recommendation,
    RecommendationRequest,
    RecommendationResponse,
)
from agents import TechnologyAgent, OrganizationAgent, ResearchAgent
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="HR Recommendation System",
    description="AI-powered employee-to-position matching system using specialized agents",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agents
technology_agent = TechnologyAgent()
organization_agent = OrganizationAgent()
research_agent = ResearchAgent()

AGENTS = {
    "technology": technology_agent,
    "organization": organization_agent,
    "research": research_agent,
}


@app.get("/")
def read_root():
    """Root endpoint with API information."""
    return {
        "message": "HR Recommendation System API",
        "version": "1.0.0",
        "endpoints": {
            "employees": "/employees",
            "positions": "/positions",
            "recommend": "/recommend/{employee_id}",
            "recommendations": "/recommendations/{employee_id}",
        }
    }


@app.get("/employees", response_model=List[Employee])
def get_employees(
    limit: int = 100,
    db: Database = Depends(get_database)
):
    """Get all employees."""
    try:
        employees = db.get_all_employees(limit=limit)
        return employees
    except Exception as e:
        logger.error(f"Error fetching employees: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/employees/{employee_id}", response_model=Employee)
def get_employee(
    employee_id: str,
    db: Database = Depends(get_database)
):
    """Get a specific employee by ID."""
    try:
        employee = db.get_employee(employee_id)
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")
        return employee
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching employee {employee_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/positions", response_model=List[Position])
def get_positions(
    domain: Optional[str] = None,
    status: Optional[str] = "open",
    limit: int = 100,
    db: Database = Depends(get_database)
):
    """Get all positions, optionally filtered by domain and status."""
    try:
        if domain:
            if domain not in ["technology", "organization", "research"]:
                raise HTTPException(
                    status_code=400,
                    detail="Domain must be one of: technology, organization, research"
                )
            positions = db.get_positions_by_domain(domain, status)
        else:
            positions = db.get_all_positions(status=status, limit=limit)
        return positions
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching positions: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/recommend/{employee_id}", response_model=RecommendationResponse)
def generate_recommendations(
    employee_id: str,
    domains: Optional[List[str]] = None,
    db: Database = Depends(get_database)
):
    """
    Generate position recommendations for an employee.
    
    - **employee_id**: UUID of the employee
    - **domains**: Optional list of domains to check (technology, organization, research)
                   If not provided, checks all domains.
    """
    try:
        # Fetch employee
        employee = db.get_employee(employee_id)
        if not employee:
            raise HTTPException(status_code=404, detail="Employee not found")
        
        # Determine which domains to check
        domains_to_check = domains if domains else ["technology", "organization", "research"]
        
        # Validate domains
        for domain in domains_to_check:
            if domain not in AGENTS:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid domain: {domain}. Must be one of: technology, organization, research"
                )
        
        all_recommendations = []
        
        # Process each domain
        for domain in domains_to_check:
            logger.info(f"Processing {domain} positions for employee {employee_id}")
            
            # Get open positions for this domain
            positions = db.get_positions_by_domain(domain, status="open")
            
            if not positions:
                logger.info(f"No open positions found for domain: {domain}")
                continue
            
            # Get agent for this domain
            agent = AGENTS[domain]
            
            # Generate recommendations
            recommendations = agent.recommend_positions(employee, positions)
            
            # Save recommendations to database
            for rec in recommendations:
                try:
                    saved_rec = db.save_recommendation(rec)
                    all_recommendations.append(saved_rec)
                except Exception as e:
                    logger.error(f"Error saving recommendation: {e}")
                    continue
        
        logger.info(f"Generated {len(all_recommendations)} recommendations for employee {employee_id}")
        
        return RecommendationResponse(
            employee=employee,
            recommendations=all_recommendations,
            total_recommendations=len(all_recommendations)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/recommendations/{employee_id}", response_model=List[Recommendation])
def get_employee_recommendations(
    employee_id: str,
    db: Database = Depends(get_database)
):
    """Get all recommendations for a specific employee."""
    try:
        recommendations = db.get_recommendations_by_employee(employee_id)
        return recommendations
    except Exception as e:
        logger.error(f"Error fetching recommendations for employee {employee_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/positions/{position_id}/recommendations", response_model=List[Recommendation])
def get_position_recommendations(
    position_id: str,
    db: Database = Depends(get_database)
):
    """Get all recommendations for a specific position."""
    try:
        recommendations = db.get_recommendations_by_position(position_id)
        return recommendations
    except Exception as e:
        logger.error(f"Error fetching recommendations for position {position_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.patch("/recommendations/{recommendation_id}/status")
def update_recommendation_status(
    recommendation_id: str,
    status: str,
    db: Database = Depends(get_database)
):
    """Update the status of a recommendation (pending, accepted, rejected, reviewed)."""
    try:
        valid_statuses = ["pending", "accepted", "rejected", "reviewed"]
        if status not in valid_statuses:
            raise HTTPException(
                status_code=400,
                detail=f"Status must be one of: {', '.join(valid_statuses)}"
            )
        
        updated = db.update_recommendation_status(recommendation_id, status)
        return updated
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating recommendation status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
