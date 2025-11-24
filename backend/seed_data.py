from app.database import SessionLocal, Base, engine
from app.models import VerificationRequest, VerificationStatus, RiskLevel, DocumentType
from datetime import datetime

Base.metadata.create_all(bind=engine)

db = SessionLocal()

sample_requests = [
    {
        "full_name": "Juan Perez Martinez",
        "email": "juan.perez@gmail.com",
        "phone": "+52555123456",
        "country": "Mexico",
        "document_type": DocumentType.INE,
        "document_number": "ABCD123456789012",
        "document_url": "https://example.com/docs/juan_ine.jpg",
        "selfie_url": "https://example.com/selfies/juan.jpg",
        "status": VerificationStatus.APPROVED,
        "risk_score": 5.0,
        "risk_level": RiskLevel.LOW,
        "created_at": datetime(2024, 1, 15, 10, 30)
    },
    {
        "full_name": "Maria Lopez Garcia",
        "email": "maria.lopez@yahoo.com",
        "phone": "+52555987654",
        "country": "Mexico",
        "document_type": DocumentType.PASSPORT,
        "document_number": "P987654321",
        "document_url": "https://example.com/docs/maria_passport.jpg",
        "selfie_url": "https://example.com/selfies/maria.jpg",
        "status": VerificationStatus.PENDING,
        "risk_score": 15.0,
        "risk_level": RiskLevel.LOW,
        "created_at": datetime(2024, 2, 20, 14, 45)
    },
    {
        "full_name": "Carlos Rodriguez",
        "email": "carlos@tempmail.com",
        "phone": "+52555111222",
        "country": "Mexico",
        "document_type": DocumentType.LICENSE,
        "document_number": "LIC12345",
        "document_url": None,
        "selfie_url": None,
        "status": VerificationStatus.REQUIRES_INFO,
        "risk_score": 60.0,
        "risk_level": RiskLevel.HIGH,
        "created_at": datetime(2024, 3, 5, 9, 15)
    },
    {
        "full_name": "Ana Sofia Mendez",
        "email": "ana.mendez@hotmail.com",
        "phone": "+52555444555",
        "country": "Mexico",
        "document_type": DocumentType.INE,
        "document_number": "MENANA890123XYZ45",
        "document_url": "https://example.com/docs/ana_ine.jpg",
        "selfie_url": "https://example.com/selfies/ana.jpg",
        "status": VerificationStatus.APPROVED,
        "risk_score": 10.0,
        "risk_level": RiskLevel.LOW,
        "created_at": datetime(2024, 3, 10, 16, 20)
    },
    {
        "full_name": "Roberto Sanchez",
        "email": "roberto@gmail.com",
        "phone": "+52555666777",
        "country": "Mexico",
        "document_type": DocumentType.PASSPORT,
        "document_number": "P11223344",
        "document_url": "https://example.com/docs/roberto_passport.jpg",
        "selfie_url": None,
        "status": VerificationStatus.PENDING,
        "risk_score": 30.0,
        "risk_level": RiskLevel.MEDIUM,
        "created_at": datetime(2024, 3, 15, 11, 0)
    }
]

try:
    for req_data in sample_requests:
        existing = db.query(VerificationRequest).filter(
            VerificationRequest.email == req_data["email"]
        ).first()
        
        if not existing:
            request = VerificationRequest(**req_data)
            db.add(request)
    
    db.commit()
    print("Sample data loaded successfully!")
    
except Exception as e:
    db.rollback()
    print(f"Error loading sample data: {e}")
    
finally:
    db.close()

