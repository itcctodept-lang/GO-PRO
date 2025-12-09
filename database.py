from supabase import create_client, Client
from typing import List, Optional, Dict, Any
from config import get_settings
from models import Employee, Position, Recommendation
import json


class Database:
    """Supabase database client wrapper."""
    
    def __init__(self):
        settings = get_settings()
        self.client: Client = create_client(
            settings.supabase_url,
            settings.supabase_key
        )
    
    # Employee operations
    def get_employee(self, employee_id: str) -> Optional[Dict[str, Any]]:
        """Fetch employee by ID."""
        response = self.client.table("gp_employees").select("*").eq("id", employee_id).execute()
        return response.data[0] if response.data else None
    
    def get_all_employees(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetch all employees."""
        response = self.client.table("gp_employees").select("*").limit(limit).execute()
        return response.data
    
    def create_employee(self, employee_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new employee."""
        response = self.client.table("gp_employees").insert(employee_data).execute()
        return response.data[0]
    
    # Position operations
    def get_position(self, position_id: str) -> Optional[Dict[str, Any]]:
        """Fetch position by ID."""
        response = self.client.table("gp_positions").select("*").eq("id", position_id).execute()
        return response.data[0] if response.data else None
    
    def get_positions_by_domain(self, domain: str, status: str = "open") -> List[Dict[str, Any]]:
        """Fetch open positions by domain."""
        response = (
            self.client.table("gp_positions")
            .select("*")
            .eq("domain", domain)
            .eq("status", status)
            .execute()
        )
        return response.data
    
    def get_all_positions(self, status: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetch all positions, optionally filtered by status."""
        query = self.client.table("gp_positions").select("*").limit(limit)
        if status:
            query = query.eq("status", status)
        response = query.execute()
        return response.data
    
    def create_position(self, position_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new position."""
        response = self.client.table("gp_positions").insert(position_data).execute()
        return response.data[0]
    
    # Recommendation operations
    def save_recommendation(self, recommendation_data: Dict[str, Any]) -> Dict[str, Any]:
        """Save a recommendation to the database."""
        # Convert Decimal to float for JSON serialization
        if "match_score" in recommendation_data:
            recommendation_data["match_score"] = float(recommendation_data["match_score"])
        
        response = self.client.table("gp_recommendations").insert(recommendation_data).execute()
        return response.data[0]
    
    def get_recommendations_by_employee(self, employee_id: str) -> List[Dict[str, Any]]:
        """Fetch all recommendations for an employee."""
        response = (
            self.client.table("gp_recommendations")
            .select("*, gp_positions(*)")
            .eq("employee_id", employee_id)
            .order("recommended_at", desc=True)
            .execute()
        )
        return response.data
    
    def get_recommendations_by_position(self, position_id: str) -> List[Dict[str, Any]]:
        """Fetch all recommendations for a position."""
        response = (
            self.client.table("gp_recommendations")
            .select("*, gp_employees(*)")
            .eq("position_id", position_id)
            .order("match_score", desc=True)
            .execute()
        )
        return response.data
    
    def update_recommendation_status(self, recommendation_id: str, status: str) -> Dict[str, Any]:
        """Update recommendation status."""
        response = (
            self.client.table("gp_recommendations")
            .update({"status": status})
            .eq("id", recommendation_id)
            .execute()
        )
        return response.data[0]


# Singleton instance
_db_instance: Optional[Database] = None


def get_database() -> Database:
    """Get database singleton instance."""
    global _db_instance
    if _db_instance is None:
        _db_instance = Database()
    return _db_instance
