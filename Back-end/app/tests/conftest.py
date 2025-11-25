"""Test configuration and fixtures."""
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)


@pytest.fixture
def sample_hotel():
    """Sample hotel data for testing."""
    return {
        "id": 1,
        "nome": "Test Hotel",
        "endereco": "Test Street, 123",
        "cidade": "Test City",
        "estado": "TC",
        "pais": "Test Country",
        "preco_diaria": 100.0,
        "classificacao": 4.0,
        "descricao": "Test hotel description"
    }
