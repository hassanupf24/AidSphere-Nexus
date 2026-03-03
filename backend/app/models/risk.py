"""
AidSphere Nexus - Risk Assessment & Forecasting Models
Resource burn-rate, supply risk, climate overlays, conflict proximity.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class RiskCategory(str, enum.Enum):
    BUDGET = "budget"
    SUPPLY_CHAIN = "supply_chain"
    CLIMATE = "climate"
    FOOD_SECURITY = "food_security"
    CONFLICT = "conflict"
    OPERATIONAL = "operational"
    COMPLIANCE = "compliance"


class RiskLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class RiskAssessment(Base):
    """Risk assessments with AI confidence and human override support."""
    __tablename__ = "risk_assessments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    category = Column(Enum(RiskCategory), nullable=False)
    title = Column(String(255), nullable=False)
    title_ar = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    description_ar = Column(Text, nullable=True)
    risk_level = Column(Enum(RiskLevel), default=RiskLevel.LOW)
    risk_score = Column(Float, default=0.0)  # 0-1
    confidence = Column(Float, default=0.0)  # 0-1
    uncertainty_range = Column(JSON, nullable=True)  # {"low": 0.3, "high": 0.7}
    # AI analysis
    contributing_factors = Column(JSON, default=list)
    recommended_actions = Column(JSON, default=list)
    model_version = Column(String(50), nullable=True)
    model_limitations = Column(Text, nullable=True)
    # Human review
    is_reviewed = Column(Boolean, default=False)
    reviewed_by = Column(UUID(as_uuid=True), nullable=True)
    human_risk_override = Column(Enum(RiskLevel), nullable=True)
    override_justification = Column(Text, nullable=True)
    contextual_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="risk_assessments")

    @property
    def effective_risk_level(self) -> RiskLevel:
        """Returns human override if set, otherwise AI assessment."""
        return self.human_risk_override or self.risk_level


class RiskForecast(Base):
    """Time-series risk forecasts (burn rate, supply, climate)."""
    __tablename__ = "risk_forecasts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    forecast_type = Column(String(100), nullable=False)  # burn_rate, supply, climate
    forecast_horizon_days = Column(Float, nullable=True)
    predicted_value = Column(Float, nullable=True)
    confidence_interval_low = Column(Float, nullable=True)
    confidence_interval_high = Column(Float, nullable=True)
    model_accuracy = Column(Float, nullable=True)
    input_data_quality = Column(Float, nullable=True)  # 0-1
    assumptions = Column(JSON, default=list)
    limitations = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
