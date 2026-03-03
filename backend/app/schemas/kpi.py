"""
AidSphere Nexus - KPI Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class KPIMetricCreate(BaseModel):
    project_id: UUID
    name: str = Field(..., min_length=2, max_length=255)
    name_ar: Optional[str] = None
    category: str
    unit: Optional[str] = None
    target_value: float
    baseline_value: Optional[float] = None
    reporting_period: Optional[str] = None
    data_source: Optional[str] = None


class KPIMetricUpdate(BaseModel):
    actual_value: Optional[float] = None
    notes: Optional[str] = None
    is_validated: Optional[bool] = None


class KPIMetricResponse(BaseModel):
    id: UUID
    project_id: UUID
    name: str
    name_ar: Optional[str] = None
    category: str
    unit: Optional[str] = None
    target_value: float
    actual_value: float
    baseline_value: Optional[float] = None
    deviation_percentage: float
    deviation_severity: Optional[str] = None
    trend_direction: Optional[str] = None
    ai_insight: Optional[str] = None
    ai_confidence: Optional[float] = None
    ai_risk_score: Optional[float] = None
    achievement_rate: float
    is_on_track: bool
    is_validated: bool
    created_at: datetime

    class Config:
        from_attributes = True


class KPIThresholdUpdate(BaseModel):
    warning_threshold: Optional[float] = Field(None, ge=0, le=100)
    critical_threshold: Optional[float] = Field(None, ge=0, le=100)
    auto_alert: Optional[bool] = None
    adjustment_notes: Optional[str] = None
