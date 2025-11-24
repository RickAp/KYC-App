from sqlalchemy import Column, Integer, String, DateTime, Float, Enum as SQLEnum
from datetime import datetime
import enum
from app.database import Base

class VerificationStatus(enum.Enum):
    PENDING = "pendiente"
    APPROVED = "aprobada"
    REJECTED = "rechazada"
    REQUIRES_INFO = "requiere_informacion"

class RiskLevel(enum.Enum):
    LOW = "bajo"
    MEDIUM = "medio"
    HIGH = "alto"

class DocumentType(enum.Enum):
    INE = "INE"
    PASSPORT = "Pasaporte"
    LICENSE = "Licencia"

class VerificationRequest(Base):
    __tablename__ = "verification_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, nullable=False, index=True)
    phone = Column(String, nullable=False)
    country = Column(String, nullable=False, index=True)
    document_type = Column(SQLEnum(DocumentType), nullable=False)
    document_number = Column(String, nullable=False)
    document_url = Column(String, nullable=True)
    selfie_url = Column(String, nullable=True)
    status = Column(SQLEnum(VerificationStatus), default=VerificationStatus.PENDING, index=True)
    risk_score = Column(Float, default=0.0)
    risk_level = Column(SQLEnum(RiskLevel), default=RiskLevel.LOW)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

