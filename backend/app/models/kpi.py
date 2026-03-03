"""
AidSphere Nexus - KPI & Operational Intelligence Models
Budget vs progress deviation, timeline slippage alerts, context-based milestone risk scoring.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float, Integer, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class KPICategory(str, enum.Enum):
    BUDGET = "budget"
    TIMELINE = "timeline"
    OUTPUT = "output"
    OUTCOME = "outcome"
    IMPACT = "impact"
    EFFICIENCY = "efficiency"


class AlertSeverity(str, enum.Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


class KPIMetric(Base):
    """Operational KPI metrics with deviation detection."""
    __tablename__ = "kpi_metrics"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    name = Column(String(255), nullable=False)
    name_ar = Column(String(255), nullable=True)
    category = Column(Enum(KPICategory), nullable=False)
    unit = Column(String(50), nullable=True)  # %, count, USD, etc.
    target_value = Column(Float, nullable=False)
    actual_value = Column(Float, default=0.0)
    baseline_value = Column(Float, nullable=True)
    # Deviation analysis
    deviation_percentage = Column(Float, default=0.0)
    deviation_severity = Column(Enum(AlertSeverity), nullable=True)
    trend_direction = Column(String(20), nullable=True)  # improving, declining, stable
    # AI-generated insights
    ai_insight = Column(Text, nullable=True)
    ai_confidence = Column(Float, nullable=True)
    ai_risk_score = Column(Float, nullable=True)  # 0-1
    # Context
    reporting_period = Column(String(50), nullable=True)
    data_source = Column(String(100), nullable=True)
    notes = Column(Text, nullable=True)
    is_validated = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="kpi_metrics")

    @property
    def achievement_rate(self) -> float:
        if self.target_value == 0:
            return 0.0
        return round((self.actual_value / self.target_value) * 100, 2)

    @property
    def is_on_track(self) -> bool:
        return abs(self.deviation_percentage) <= 10.0


class KPIThreshold(Base):
    """Human-adjustable thresholds for KPI alerting."""
    __tablename__ = "kpi_thresholds"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    kpi_category = Column(Enum(KPICategory), nullable=False)
    warning_threshold = Column(Float, default=10.0)  # % deviation
    critical_threshold = Column(Float, default=25.0)
    auto_alert = Column(Boolean, default=True)
    adjusted_by = Column(UUID(as_uuid=True), nullable=True)
    adjustment_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
