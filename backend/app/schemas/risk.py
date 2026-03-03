"""
AidSphere Nexus - Risk Schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class RiskAssessmentResponse(BaseModel):
    id: UUID
    project_id: UUID
    category: str
    title: str
    title_ar: Optional[str] = None
    description: Optional[str] = None
    description_ar: Optional[str] = None
    risk_level: str
    risk_score: float
    confidence: float
    uncertainty_range: Optional[dict] = None
    contributing_factors: list = Field(default_factory=list)
    recommended_actions: list = Field(default_factory=list)
    model_limitations: Optional[str] = None
    effective_risk_level: str
    is_reviewed: bool
    human_risk_override: Optional[str] = None
    override_justification: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class RiskOverride(BaseModel):
    risk_level: str
    justification: str = Field(..., min_length=10)
    contextual_notes: Optional[str] = None


class RiskForecastResponse(BaseModel):
    id: UUID
    project_id: UUID
    forecast_type: str
    forecast_horizon_days: Optional[float] = None
    predicted_value: Optional[float] = None
    confidence_interval_low: Optional[float] = None
    confidence_interval_high: Optional[float] = None
    model_accuracy: Optional[float] = None
    assumptions: list = Field(default_factory=list)
    limitations: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
