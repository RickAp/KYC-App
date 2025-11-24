from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional
import re

class VerificationRequestCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=8, max_length=20)
    country: str = Field(..., min_length=2, max_length=100)
    document_type: str
    document_number: str = Field(..., min_length=5, max_length=50)
    document_url: Optional[str] = None
    selfie_url: Optional[str] = None
    
    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        phone_pattern = re.compile(r'^\+?[1-9]\d{1,14}$')
        cleaned = re.sub(r'[\s\-\(\)]', '', v)
        if not phone_pattern.match(cleaned):
            raise ValueError('Invalid phone format')
        return v
    
    @field_validator('document_type')
    @classmethod
    def validate_document_type(cls, v):
        valid_types = ['INE', 'Pasaporte', 'Licencia']
        if v not in valid_types:
            raise ValueError(f'Document type must be one of {valid_types}')
        return v

class VerificationRequestUpdate(BaseModel):
    status: str
    
    @field_validator('status')
    @classmethod
    def validate_status(cls, v):
        valid_statuses = ['pendiente', 'aprobada', 'rechazada', 'requiere_informacion']
        if v not in valid_statuses:
            raise ValueError(f'Status must be one of {valid_statuses}')
        return v

class VerificationRequestResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    country: str
    document_type: str
    document_number: str
    document_url: Optional[str] = None
    selfie_url: Optional[str] = None
    status: str
    risk_score: float
    risk_level: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

