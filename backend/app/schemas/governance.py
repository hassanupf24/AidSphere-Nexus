"""
AidSphere Nexus - Governance Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class GovernanceFlagResponse(BaseModel):
    id: UUID
    organization_id: UUID
    project_id: Optional[UUID] = None
    flag_type: str
    severity: str
    title: str
    title_ar: Optional[str] = None
    description: Optional[str] = None
    description_ar: Optional[str] = None
    detection_confidence: float
    evidence_summary: list = Field(default_factory=list)
    recommended_actions: list = Field(default_factory=list)
    model_limitations: Optional[str] = None
    is_resolved: bool
    is_false_positive: bool
    created_at: datetime

    class Config:
        from_attributes = True


class GovernanceFlagResolve(BaseModel):
    resolution_notes: str = Field(..., min_length=10)
    is_false_positive: bool = False
    false_positive_reason: Optional[str] = None


class ProcurementRecordCreate(BaseModel):
    organization_id: UUID
    project_id: Optional[UUID] = None
    vendor_name: str = Field(..., min_length=2, max_length=255)
    item_description: Optional[str] = None
    amount: float = Field(..., gt=0)
    currency: str = Field(default="USD", max_length=10)
    procurement_method: Optional[str] = None
    is_competitive: bool = True
    num_bids_received: Optional[str] = None
    justification: Optional[str] = None
