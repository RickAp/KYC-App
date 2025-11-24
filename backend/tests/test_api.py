import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db, get_mongo
from unittest.mock import MagicMock

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

def override_get_mongo():
    mock_collection = MagicMock()
    return mock_collection

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_mongo] = override_get_mongo

client = TestClient(app)

def test_create_verification_request():
    response = client.post(
        "/api/verification-requests",
        json={
            "full_name": "Juan Perez",
            "email": "juan@example.com",
            "phone": "+52123456789",
            "country": "Mexico",
            "document_type": "INE",
            "document_number": "ABCD123456789",
            "document_url": "http://example.com/doc.jpg",
            "selfie_url": "http://example.com/selfie.jpg"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["full_name"] == "Juan Perez"
    assert data["email"] == "juan@example.com"
    assert "risk_score" in data
    assert "risk_level" in data

def test_list_verification_requests():
    response = client.get("/api/verification-requests")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_verification_request():
    create_response = client.post(
        "/api/verification-requests",
        json={
            "full_name": "Maria Lopez",
            "email": "maria@example.com",
            "phone": "+52987654321",
            "country": "Mexico",
            "document_type": "Pasaporte",
            "document_number": "P123456789",
            "document_url": "http://example.com/doc2.jpg",
            "selfie_url": "http://example.com/selfie2.jpg"
        }
    )
    request_id = create_response.json()["id"]
    
    response = client.get(f"/api/verification-requests/{request_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == request_id
    assert data["full_name"] == "Maria Lopez"

def test_update_verification_request_status():
    create_response = client.post(
        "/api/verification-requests",
        json={
            "full_name": "Carlos Gomez",
            "email": "carlos@example.com",
            "phone": "+52111222333",
            "country": "Mexico",
            "document_type": "Licencia",
            "document_number": "L987654321",
            "document_url": "http://example.com/doc3.jpg",
            "selfie_url": "http://example.com/selfie3.jpg"
        }
    )
    request_id = create_response.json()["id"]
    
    response = client.patch(
        f"/api/verification-requests/{request_id}",
        json={"status": "aprobada"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "aprobada"

