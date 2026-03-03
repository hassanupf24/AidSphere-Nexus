"""
AidSphere Nexus - Field Data Integrity Models
Offline-first mobile support, anomaly detection, enumerator analytics.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float,
    Integer, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class SubmissionStatus(str, enum.Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    FLAGGED = "flagged"
    REJECTED = "rejected"


class AnomalyType(str, enum.Enum):
    OUTLIER = "outlier"
    MISSING_DATA = "missing_data"
    DUPLICATE = "duplicate"
    INCONSISTENCY = "inconsistency"
    TIMESTAMP_ANOMALY = "timestamp_anomaly"
    GPS_ANOMALY = "gps_anomaly"
    PATTERN_DEVIATION = "pattern_deviation"


class FieldSubmission(Base):
    """Field data submissions with quality scoring."""
    __tablename__ = "field_submissions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    enumerator_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    form_type = Column(String(100), nullable=False)
    form_version = Column(String(50), nullable=True)
    status = Column(Enum(SubmissionStatus), default=SubmissionStatus.PENDING)
    # Data payload
    data_payload = Column(JSON, nullable=False, default=dict)
    # Quality metrics
    completeness_score = Column(Float, default=0.0)  # 0-1
    consistency_score = Column(Float, default=0.0)  # 0-1
    overall_quality_score = Column(Float, default=0.0)  # 0-1
    # Metadata
    device_id = Column(String(100), nullable=True)
    gps_latitude = Column(Float, nullable=True)
    gps_longitude = Column(Float, nullable=True)
    submission_duration_seconds = Column(Integer, nullable=True)
    is_offline_submission = Column(Boolean, default=False)
    synced_at = Column(DateTime, nullable=True)
    # Enumerator performance
    enumerator_quality_avg = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="field_submissions")
    anomalies = relationship("FieldAnomaly", back_populates="submission")

    def __repr__(self):
        return f"<FieldSubmission {self.id} ({self.status.value})>"


class FieldAnomaly(Base):
    """Detected anomalies in field data submissions."""
    __tablename__ = "field_anomalies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    submission_id = Column(UUID(as_uuid=True), ForeignKey("field_submissions.id"), nullable=False)
    anomaly_type = Column(Enum(AnomalyType), nullable=False)
    field_name = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    description_ar = Column(Text, nullable=True)
    severity = Column(String(20), default="warning")  # info, warning, critical
    confidence = Column(Float, default=0.0)  # 0-1
    expected_value = Column(String(255), nullable=True)
    actual_value = Column(String(255), nullable=True)
    is_resolved = Column(Boolean, default=False)
    resolved_by = Column(UUID(as_uuid=True), nullable=True)
    resolution_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    submission = relationship("FieldSubmission", back_populates="anomalies")
