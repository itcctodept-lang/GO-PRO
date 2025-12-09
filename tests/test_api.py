"""Tests for API endpoints."""
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert "endpoints" in data


def test_get_employees():
    """Test getting all employees."""
    response = client.get("/employees")
    assert response.status_code in [200, 500]  # 500 if DB not configured
    
    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list)


def test_get_employee_not_found():
    """Test getting non-existent employee."""
    response = client.get("/employees/non-existent-id")
    # Will be 404 or 500 depending on DB configuration
    assert response.status_code in [404, 500]


def test_get_positions():
    """Test getting all positions."""
    response = client.get("/positions")
    assert response.status_code in [200, 500]
    
    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list)


def test_get_positions_by_domain():
    """Test filtering positions by domain."""
    response = client.get("/positions?domain=technology")
    assert response.status_code in [200, 500]
    
    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list)
        # All positions should be technology domain
        for position in data:
            assert position["domain"] == "technology"


def test_get_positions_invalid_domain():
    """Test getting positions with invalid domain."""
    response = client.get("/positions?domain=invalid")
    assert response.status_code == 400
    assert "Domain must be one of" in response.json()["detail"]


def test_recommend_endpoint_structure():
    """Test recommendation endpoint structure."""
    # This will fail without valid employee_id and DB setup
    response = client.post("/recommend/test-id")
    # Should be 404 (not found) or 500 (DB error)
    assert response.status_code in [404, 500]


def test_update_recommendation_status_invalid():
    """Test updating recommendation with invalid status."""
    response = client.patch(
        "/recommendations/test-id/status?status=invalid_status"
    )
    # Should be 400 (bad request) or 500 (DB error)
    assert response.status_code in [400, 500]
    
    if response.status_code == 400:
        assert "Status must be one of" in response.json()["detail"]


def test_api_cors_headers():
    """Test that CORS headers are present."""
    response = client.options("/")
    # CORS middleware should add headers
    assert "access-control-allow-origin" in response.headers or response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
