"""
AidSphere Nexus - Audit & Human-in-the-Loop Models
Full activity tracking, HITL review records, override audit logging.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, JSON, Boolean
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class AuditAction(str, enum.Enum):
    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"
    LOGIN = "login"
    LOGOUT = "logout"
    EXPORT = "export"
    AI_QUERY = "ai_query"
    HITL_APPROVE = "hitl_approve"
    HITL_REJECT = "hitl_reject"
    HITL_OVERRIDE = "hitl_override"
    SENSITIVE_ACCESS = "sensitive_access"


class AuditLog(Base):
    """Immutable audit trail for all system activities."""
    __tablename__ = "audit_logs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    organization_id = Column(UUID(as_uuid=True), nullable=True)
    action = Column(Enum(AuditAction), nullable=False)
    resource_type = Column(String(100), nullable=False)  # user, project, beneficiary, etc.
    resource_id = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    ip_address = Column(String(50), nullable=True)
    user_agent = Column(String(500), nullable=True)
    request_path = Column(String(500), nullable=True)
    request_method = Column(String(10), nullable=True)
    response_status = Column(String(10), nullable=True)
    details = Column(JSON, default=dict)  # Additional context
    data_sensitivity = Column(String(50), default="sensitive")
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="audit_logs")

    def __repr__(self):
        return f"<AuditLog {self.action.value} on {self.resource_type} by {self.user_id}>"


class HITLStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    OVERRIDE = "override"
    EXPIRED = "expired"


class HITLReview(Base):
    """Human-in-the-Loop review records. Every AI output must pass through HITL."""
    __tablename__ = "hitl_reviews"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    reviewer_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    module = Column(String(100), nullable=False)  # kpi, risk, beneficiary, etc.
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(255), nullable=False)
    # AI output being reviewed
    ai_output_summary = Column(Text, nullable=True)
    ai_confidence = Column(String(20), nullable=True)
    ai_model_version = Column(String(50), nullable=True)
    # Review decision
    status = Column(Enum(HITLStatus), default=HITLStatus.PENDING)
    decision_notes = Column(Text, nullable=True)
    contextual_justification = Column(Text, nullable=True)
    # Override tracking
    original_value = Column(JSON, nullable=True)
    override_value = Column(JSON, nullable=True)
    override_reason = Column(Text, nullable=True)
    # Timestamps
    submitted_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)
    expires_at = Column(DateTime, nullable=True)

    # Relationships
    reviewer = relationship("User", back_populates="hitl_reviews")

    @property
    def is_pending(self) -> bool:
        return self.status == HITLStatus.PENDING

    def __repr__(self):
        return f"<HITLReview {self.module}/{self.resource_type} ({self.status.value})>"
