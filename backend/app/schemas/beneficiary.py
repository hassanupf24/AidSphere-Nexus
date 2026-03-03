"""
AidSphere Nexus - Beneficiary Schemas
Highly sensitive data - includes masking rules.
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class BeneficiaryCreate(BaseModel):
    project_id: UUID
    external_id: Optional[str] = None
    full_name: Optional[str] = None  # Will be encrypted before storage
    gender: Optional[str] = None
    age: Optional[int] = Field(None, ge=0, le=150)
    household_size: Optional[int] = Field(None, ge=0)
    displacement_status: Optional[str] = "not_applicable"
    location_region: Optional[str] = None
    location_district: Optional[str] = None
    income_level: Optional[str] = None
    education_level: Optional[str] = None
    has_disability: bool = False
    disability_type: Optional[str] = None


class BeneficiaryResponse(BaseModel):
    id: UUID
    project_id: UUID
    external_id: Optional[str] = None
    gender: Optional[str] = None
    age: Optional[int] = None
    household_size: Optional[int] = None
    displacement_status: Optional[str] = None
    location_region: Optional[str] = None
    vulnerability_cluster: Optional[str] = None
    is_duplicate_flag: bool
    is_active: bool
    # Note: full_name is NEVER returned in API responses - masked version only
    masked_name: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class BeneficiaryAssessmentResponse(BaseModel):
    id: UUID
    assessment_type: str
    vulnerability_score: Optional[float] = None
    confidence_level: float
    uncertainty_range_low: Optional[float] = None
    uncertainty_range_high: Optional[float] = None
    contributing_factors: list = Field(default_factory=list)
    model_version: Optional[str] = None
    limitations: Optional[str] = None
    is_validated: bool
    bias_flags: list = Field(default_factory=list)
    created_at: datetime

    class Config:
        from_attributes = True
