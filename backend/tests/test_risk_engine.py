import pytest
from app.risk_engine import RiskEngine

def test_risk_score_with_risky_email():
    data = {
        'email': 'test@tempmail.com',
        'country': 'Mexico',
        'document_number': '123456789',
        'document_url': 'http://example.com/doc.jpg',
        'selfie_url': 'http://example.com/selfie.jpg'
    }
    score = RiskEngine.calculate_risk_score(data)
    assert score == 30.0

def test_risk_score_with_restricted_country():
    data = {
        'email': 'test@gmail.com',
        'country': 'Iran',
        'document_number': '123456789',
        'document_url': 'http://example.com/doc.jpg',
        'selfie_url': 'http://example.com/selfie.jpg'
    }
    score = RiskEngine.calculate_risk_score(data)
    assert score == 40.0

def test_risk_score_with_short_document():
    data = {
        'email': 'test@gmail.com',
        'country': 'Mexico',
        'document_number': '123',
        'document_url': 'http://example.com/doc.jpg',
        'selfie_url': 'http://example.com/selfie.jpg'
    }
    score = RiskEngine.calculate_risk_score(data)
    assert score == 20.0

def test_risk_score_without_documents():
    data = {
        'email': 'test@gmail.com',
        'country': 'Mexico',
        'document_number': '123456789',
        'document_url': None,
        'selfie_url': None
    }
    score = RiskEngine.calculate_risk_score(data)
    assert score == 10.0

def test_risk_score_multiple_issues():
    data = {
        'email': 'test@guerrillamail.com',
        'country': 'North Korea',
        'document_number': '12345',
        'document_url': None,
        'selfie_url': None
    }
    score = RiskEngine.calculate_risk_score(data)
    assert score == 100.0

def test_risk_level_low():
    level = RiskEngine.get_risk_level(10.0)
    assert level == 'bajo'

def test_risk_level_medium():
    level = RiskEngine.get_risk_level(30.0)
    assert level == 'medio'

def test_risk_level_high():
    level = RiskEngine.get_risk_level(60.0)
    assert level == 'alto'

