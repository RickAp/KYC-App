from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import engine, get_db, get_mongo, Base
from app.models import VerificationRequest, VerificationStatus, RiskLevel, DocumentType
from app.schemas import VerificationRequestCreate, VerificationRequestUpdate, VerificationRequestResponse
from app.risk_engine import RiskEngine
from app.audit import log_audit_event

Base.metadata.create_all(bind=engine)

app = FastAPI(title="KYC Verification API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "KYC Verification API"}

@app.post("/api/verification-requests", response_model=VerificationRequestResponse, status_code=201)
def create_verification_request(
    request_data: VerificationRequestCreate,
    db: Session = Depends(get_db)
):
    risk_score = RiskEngine.calculate_risk_score(request_data.model_dump())
    risk_level = RiskEngine.get_risk_level(risk_score)
    
    risk_level_map = {
        'bajo': RiskLevel.LOW,
        'medio': RiskLevel.MEDIUM,
        'alto': RiskLevel.HIGH
    }
    
    db_request = VerificationRequest(
        full_name=request_data.full_name,
        email=request_data.email,
        phone=request_data.phone,
        country=request_data.country,
        document_type=DocumentType[request_data.document_type.upper().replace(" ", "_")],
        document_number=request_data.document_number,
        document_url=request_data.document_url,
        selfie_url=request_data.selfie_url,
        status=VerificationStatus.PENDING,
        risk_score=risk_score,
        risk_level=risk_level_map[risk_level]
    )
    
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    
    audit_collection = get_mongo()
    log_audit_event(
        audit_collection,
        "REQUEST_CREATED",
        db_request.id,
        request_data.model_dump()
    )
    
    response = VerificationRequestResponse(
        id=db_request.id,
        full_name=db_request.full_name,
        email=db_request.email,
        phone=db_request.phone,
        country=db_request.country,
        document_type=db_request.document_type.value,
        document_number=db_request.document_number,
        document_url=db_request.document_url,
        selfie_url=db_request.selfie_url,
        status=db_request.status.value,
        risk_score=db_request.risk_score,
        risk_level=db_request.risk_level.value,
        created_at=db_request.created_at,
        updated_at=db_request.updated_at
    )
    
    return response

@app.get("/api/verification-requests", response_model=List[VerificationRequestResponse])
def list_verification_requests(
    name: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(VerificationRequest)
    
    if name:
        query = query.filter(VerificationRequest.full_name.ilike(f"%{name}%"))
    
    if status:
        try:
            status_enum = VerificationStatus(status)
            query = query.filter(VerificationRequest.status == status_enum)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid status value")
    
    requests = query.order_by(VerificationRequest.created_at.desc()).offset(skip).limit(limit).all()
    
    return [
        VerificationRequestResponse(
            id=req.id,
            full_name=req.full_name,
            email=req.email,
            phone=req.phone,
            country=req.country,
            document_type=req.document_type.value,
            document_number=req.document_number,
            document_url=req.document_url,
            selfie_url=req.selfie_url,
            status=req.status.value,
            risk_score=req.risk_score,
            risk_level=req.risk_level.value,
            created_at=req.created_at,
            updated_at=req.updated_at
        )
        for req in requests
    ]

@app.get("/api/verification-requests/{request_id}", response_model=VerificationRequestResponse)
def get_verification_request(
    request_id: int,
    db: Session = Depends(get_db)
):
    request = db.query(VerificationRequest).filter(VerificationRequest.id == request_id).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Verification request not found")
    
    return VerificationRequestResponse(
        id=request.id,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        country=request.country,
        document_type=request.document_type.value,
        document_number=request.document_number,
        document_url=request.document_url,
        selfie_url=request.selfie_url,
        status=request.status.value,
        risk_score=request.risk_score,
        risk_level=request.risk_level.value,
        created_at=request.created_at,
        updated_at=request.updated_at
    )

@app.patch("/api/verification-requests/{request_id}", response_model=VerificationRequestResponse)
def update_verification_request_status(
    request_id: int,
    update_data: VerificationRequestUpdate,
    db: Session = Depends(get_db)
):
    request = db.query(VerificationRequest).filter(VerificationRequest.id == request_id).first()
    
    if not request:
        raise HTTPException(status_code=404, detail="Verification request not found")
    
    old_status = request.status.value
    new_status = VerificationStatus(update_data.status)
    request.status = new_status
    
    db.commit()
    db.refresh(request)
    
    audit_collection = get_mongo()
    log_audit_event(
        audit_collection,
        "STATUS_UPDATED",
        request.id,
        {"old_status": old_status, "new_status": new_status.value}
    )
    
    return VerificationRequestResponse(
        id=request.id,
        full_name=request.full_name,
        email=request.email,
        phone=request.phone,
        country=request.country,
        document_type=request.document_type.value,
        document_number=request.document_number,
        document_url=request.document_url,
        selfie_url=request.selfie_url,
        status=request.status.value,
        risk_score=request.risk_score,
        risk_level=request.risk_level.value,
        created_at=request.created_at,
        updated_at=request.updated_at
    )

