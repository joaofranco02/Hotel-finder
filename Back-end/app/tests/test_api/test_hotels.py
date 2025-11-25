"""Tests for hotels API endpoints."""
import pytest
from fastapi.testclient import TestClient


def test_health_check(client: TestClient):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "version" in data


def test_root_endpoint(client: TestClient):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_get_hotels_endpoint(client: TestClient):
    """Test get all hotels endpoint."""
    response = client.get("/api/v1/hotels")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "results" in data
    assert isinstance(data["results"], list)


def test_get_hotels_with_search(client: TestClient):
    """Test search hotels by name."""
    response = client.get("/api/v1/hotels?search=Plaza")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "results" in data


def test_get_hotels_with_city_filter(client: TestClient):
    """Test filter hotels by city."""
    response = client.get("/api/v1/hotels?cidade=Lisboa")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "results" in data


def test_get_hotels_with_price_filter(client: TestClient):
    """Test filter hotels by price range."""
    response = client.get("/api/v1/hotels?min_price=100&max_price=200")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    for hotel in data["results"]:
        assert 100 <= hotel["preco_diaria"] <= 200


def test_get_hotel_by_id(client: TestClient):
    """Test get hotel by ID."""
    response = client.get("/api/v1/hotels/1")
    assert response.status_code in [200, 404]
    if response.status_code == 200:
        data = response.json()
        assert "id" in data
        assert "nome" in data
        assert "endereco" in data
        assert "preco_diaria" in data


def test_get_hotel_not_found(client: TestClient):
    """Test get non-existent hotel."""
    response = client.get("/api/v1/hotels/99999")
    assert response.status_code == 404


def test_search_query_endpoint(client: TestClient):
    """Test quick search endpoint."""
    response = client.get("/api/v1/hotels/search/query?q=hotel")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "results" in data


def test_get_cities(client: TestClient):
    """Test get cities list."""
    response = client.get("/api/v1/hotels/filters/cities")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_get_price_range(client: TestClient):
    """Test get price range."""
    response = client.get("/api/v1/hotels/filters/price-range")
    assert response.status_code == 200
    data = response.json()
    assert "min" in data
    assert "max" in data
    assert data["min"] <= data["max"]


def test_get_stats(client: TestClient):
    """Test get statistics."""
    response = client.get("/api/v1/hotels/stats/overview")
    assert response.status_code == 200
    data = response.json()
    assert "total_hotels" in data
    assert "total_cities" in data
    assert "avg_price" in data
    assert "min_price" in data
    assert "max_price" in data


def test_pagination(client: TestClient):
    """Test pagination."""
    response1 = client.get("/api/v1/hotels?limit=5&offset=0")
    response2 = client.get("/api/v1/hotels?limit=5&offset=5")
    
    assert response1.status_code == 200
    assert response2.status_code == 200
    
    data1 = response1.json()
    data2 = response2.json()
    
    # Results should be different
    if len(data1["results"]) > 0 and len(data2["results"]) > 0:
        assert data1["results"][0]["id"] != data2["results"][0]["id"]
