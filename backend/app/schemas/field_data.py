"""
AidSphere Nexus - Field Data Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class FieldSubmissionCreate(BaseModel):
    project_id: UUID
    form_type: str = Field(..., min_length=1, max_length=100)
    form_version: Optional[str] = None
    data_payload: dict = Field(default_factory=dict)
    device_id: Optional[str] = None
    gps_latitude: Optional[float] = Field(None, ge=-90, le=90)
    gps_longitude: Optional[float] = Field(None, ge=-180, le=180)
    submission_duration_seconds: Optional[int] = None
    is_offline_submission: bool = False


class FieldSubmissionResponse(BaseModel):
    id: UUID
    project_id: UUID
    form_type: str
    status: str
    completeness_score: float
    consistency_score: float
    overall_quality_score: float
    is_offline_submission: bool
    anomaly_count: int = 0
    created_at: datetime

    class Config:
        from_attributes = True


class FieldAnomalyResponse(BaseModel):
    id: UUID
    anomaly_type: str
    field_name: Optional[str] = None
    description: Optional[str] = None
    description_ar: Optional[str] = None
    severity: str
    confidence: float
    expected_value: Optional[str] = None
    actual_value: Optional[str] = None
    is_resolved: bool
    created_at: datetime

    class Config:
        from_attributes = True
