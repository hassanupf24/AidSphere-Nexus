"""
AidSphere Nexus - Project Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class ProjectBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    name_ar: Optional[str] = None
    description: Optional[str] = None
    description_ar: Optional[str] = None
    funding_source: Optional[str] = None
    total_budget: float = Field(default=0.0, ge=0)
    currency: str = Field(default="USD", max_length=10)
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    country: Optional[str] = None
    region: Optional[str] = None
    sector: Optional[str] = None
    target_beneficiaries: int = Field(default=0, ge=0)
    sdg_alignment: list[int] = Field(default_factory=list)


class ProjectCreate(ProjectBase):
    organization_id: UUID


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    name_ar: Optional[str] = None
    description: Optional[str] = None
    description_ar: Optional[str] = None
    status: Optional[str] = None
    spent_budget: Optional[float] = None
    end_date: Optional[date] = None


class ProjectResponse(ProjectBase):
    id: UUID
    organization_id: UUID
    status: str
    spent_budget: float
    budget_utilization: float
    created_at: datetime

    class Config:
        from_attributes = True


class MilestoneCreate(BaseModel):
    project_id: UUID
    name: str = Field(..., min_length=2, max_length=255)
    name_ar: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[date] = None
    weight: float = Field(default=1.0, ge=0)


class MilestoneResponse(BaseModel):
    id: UUID
    name: str
    name_ar: Optional[str] = None
    status: str
    due_date: Optional[date] = None
    completed_date: Optional[date] = None
    risk_score: float
    risk_confidence: float
    is_overdue: bool

    class Config:
        from_attributes = True
