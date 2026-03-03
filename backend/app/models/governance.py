"""
AidSphere Nexus - Governance & Transparency Models
Procurement anomaly detection, workflow deviation tracking, audit dashboards.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from app.database import Base


class FlagType(str, enum.Enum):
    PROCUREMENT_ANOMALY = "procurement_anomaly"
    WORKFLOW_DEVIATION = "workflow_deviation"
    COMPLIANCE_ISSUE = "compliance_issue"
    CONFLICT_OF_INTEREST = "conflict_of_interest"
    BUDGET_IRREGULARITY = "budget_irregularity"
    DOCUMENTATION_GAP = "documentation_gap"


class FlagSeverity(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class GovernanceFlag(Base):
    """AI-detected governance and transparency flags."""
    __tablename__ = "governance_flags"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=True)
    flag_type = Column(Enum(FlagType), nullable=False)
    severity = Column(Enum(FlagSeverity), default=FlagSeverity.LOW)
    title = Column(String(255), nullable=False)
    title_ar = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    description_ar = Column(Text, nullable=True)
    # AI analysis
    detection_confidence = Column(Float, default=0.0)  # 0-1
    evidence_summary = Column(JSON, default=list)
    recommended_actions = Column(JSON, default=list)
    model_limitations = Column(Text, nullable=True)
    # Resolution
    is_resolved = Column(Boolean, default=False)
    resolved_by = Column(UUID(as_uuid=True), nullable=True)
    resolution_notes = Column(Text, nullable=True)
    resolution_date = Column(DateTime, nullable=True)
    # Audit
    is_false_positive = Column(Boolean, default=False)
    false_positive_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ProcurementRecord(Base):
    """Procurement records for anomaly detection."""
    __tablename__ = "procurement_records"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=True)
    vendor_name = Column(String(255), nullable=False)
    item_description = Column(Text, nullable=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="USD")
    procurement_method = Column(String(100), nullable=True)  # competitive, sole_source, etc.
    contract_date = Column(DateTime, nullable=True)
    delivery_date = Column(DateTime, nullable=True)
    is_competitive = Column(Boolean, default=True)
    num_bids_received = Column(String(10), nullable=True)
    justification = Column(Text, nullable=True)
    # Anomaly detection
    anomaly_score = Column(Float, default=0.0)  # 0-1
    anomaly_flags = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)
