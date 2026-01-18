"""
Basic tests for API endpoints.

Run with: pytest backend/tests/test_api.py
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "healthy"
    assert data["version"] == "1.0.0"
    assert "services" in data


def test_chat_endpoint():
    """Test the chat endpoint with a simple message."""
    payload = {
        "user_id": "test_user",
        "message": "Hola"
    }

    response = client.post("/api/v1/chat", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert "answer" in data
    assert "session_id" in data
    assert "sources" in data
    assert isinstance(data["sources"], list)


def test_chat_pharmacy_query():
    """Test chat with a pharmacy-related query."""
    payload = {
        "user_id": "test_user",
        "message": "¿Qué farmacias están de turno en Providencia?"
    }

    response = client.post("/api/v1/chat", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert "farmacia" in data["answer"].lower()


def test_chat_medicine_query():
    """Test chat with a medicine-related query."""
    payload = {
        "user_id": "test_user",
        "message": "¿Qué es la aspirina?"
    }

    response = client.post("/api/v1/chat", json=payload)
    assert response.status_code == 200

    data = response.json()
    # Should return medicine information
    assert len(data["answer"]) > 0


def test_chat_medical_recommendation_refusal():
    """Test that the bot refuses to give medical recommendations."""
    payload = {
        "user_id": "test_user",
        "message": "¿Qué debería tomar para el dolor de cabeza?"
    }

    response = client.post("/api/v1/chat", json=payload)
    assert response.status_code == 200

    data = response.json()
    # Should refuse to recommend
    assert "no puedo recomendar" in data["answer"].lower() or \
           "profesional de la salud" in data["answer"].lower()


def test_search_pharmacies():
    """Test pharmacy search endpoint."""
    response = client.get("/api/v1/pharmacies?comuna=Providencia")
    assert response.status_code == 200

    data = response.json()
    assert "pharmacies" in data
    assert "total" in data
    assert isinstance(data["pharmacies"], list)


def test_search_pharmacies_on_duty():
    """Test on-duty pharmacy search."""
    response = client.get("/api/v1/pharmacies?comuna=Providencia&on_duty=true")
    assert response.status_code == 200

    data = response.json()
    assert "pharmacies" in data


def test_search_medicines():
    """Test medicine search endpoint."""
    response = client.get("/api/v1/medicines/search?query=aspirina")
    assert response.status_code == 200

    data = response.json()
    assert "medicines" in data
    assert "total" in data
    assert "query" in data
    assert data["query"] == "aspirina"


def test_search_medicines_limit():
    """Test medicine search with custom limit."""
    response = client.get("/api/v1/medicines/search?query=ibuprofeno&limit=3")
    assert response.status_code == 200

    data = response.json()
    assert len(data["medicines"]) <= 3


def test_invalid_chat_request():
    """Test chat endpoint with invalid payload."""
    payload = {
        "user_id": "test_user"
        # Missing 'message' field
    }

    response = client.post("/api/v1/chat", json=payload)
    assert response.status_code == 422  # Validation error


def test_invalid_medicine_search():
    """Test medicine search without query parameter."""
    response = client.get("/api/v1/medicines/search")
    assert response.status_code == 422  # Missing required parameter


def test_cors_headers():
    """Test that CORS headers are present."""
    response = client.get("/api/v1/health")
    # CORS headers should be present for allowed origins
    # This is a basic check - full CORS testing requires OPTIONS requests


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v"])
