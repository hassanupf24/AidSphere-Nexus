"""
AidSphere Nexus - Beneficiary & Vulnerability Models
Highly Sensitive data tier - encrypted storage, masked outputs, audit-logged access.
"""
import uuid
import enum
from datetime import datetime, date
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float,
    Date, Integer, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class Gender(str, enum.Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"


class DisplacementStatus(str, enum.Enum):
    HOST_COMMUNITY = "host_community"
    IDP = "internally_displaced"
    REFUGEE = "refugee"
    RETURNEE = "returnee"
    STATELESS = "stateless"
    NOT_APPLICABLE = "not_applicable"


class Beneficiary(Base):
    """
    Beneficiary records - HIGHLY SENSITIVE data tier.
    All access is audit-logged. PII fields are encrypted at rest.
    """
    __tablename__ = "beneficiaries"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    # PII fields - encrypted at application layer
    external_id = Column(String(100), nullable=True, index=True)  # Anonymized external ID
    full_name_encrypted = Column(Text, nullable=True)  # AES-256 encrypted
    gender = Column(Enum(Gender), nullable=True)
    age = Column(Integer, nullable=True)
    date_of_birth = Column(Date, nullable=True)
    household_size = Column(Integer, nullable=True)
    displacement_status = Column(Enum(DisplacementStatus), default=DisplacementStatus.NOT_APPLICABLE)
    location_region = Column(String(255), nullable=True)
    location_district = Column(String(255), nullable=True)
    # Socioeconomic indicators
    income_level = Column(String(50), nullable=True)
    education_level = Column(String(50), nullable=True)
    has_disability = Column(Boolean, default=False)
    disability_type = Column(String(100), nullable=True)
    # Targeting metadata
    vulnerability_cluster = Column(String(100), nullable=True)
    is_duplicate_flag = Column(Boolean, default=False)
    dedup_confidence = Column(Float, nullable=True)
    enrollment_date = Column(Date, nullable=True)
    is_active = Column(Boolean, default=True)
    extra_data = Column(JSON, default=dict)
    data_sensitivity = Column(String(50), default="highly_sensitive")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="beneficiaries")
    assessments = relationship("BeneficiaryAssessment", back_populates="beneficiary")

    def __repr__(self):
        return f"<Beneficiary {self.external_id} (Project: {self.project_id})>"


class BeneficiaryAssessment(Base):
    """
    AI-generated vulnerability assessments for beneficiaries.
    All outputs include confidence levels and require manual validation.
    """
    __tablename__ = "beneficiary_assessments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    beneficiary_id = Column(UUID(as_uuid=True), ForeignKey("beneficiaries.id"), nullable=False)
    assessment_type = Column(String(100), nullable=False)  # vulnerability, targeting, etc.
    # Scoring with mandatory confidence
    vulnerability_score = Column(Float, nullable=True)  # 0-1
    confidence_level = Column(Float, nullable=False, default=0.0)  # 0-1
    uncertainty_range_low = Column(Float, nullable=True)
    uncertainty_range_high = Column(Float, nullable=True)
    # Explainability
    contributing_factors = Column(JSON, default=list)  # List of factor dicts
    model_version = Column(String(50), nullable=True)
    methodology_notes = Column(Text, nullable=True)
    limitations = Column(Text, nullable=True)  # Model limitations for this assessment
    # Human validation
    is_validated = Column(Boolean, default=False)
    validated_by = Column(UUID(as_uuid=True), nullable=True)
    validation_notes = Column(Text, nullable=True)
    validation_date = Column(DateTime, nullable=True)
    # Bias monitoring
    bias_flags = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    beneficiary = relationship("Beneficiary", back_populates="assessments")
