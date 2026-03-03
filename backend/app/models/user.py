"""
AidSphere Nexus - User & Role Models
Implements RBAC with granular permission control.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, Boolean, DateTime, Enum, Text, ForeignKey, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class UserRole(str, enum.Enum):
    """System roles with hierarchical permissions."""
    FIELD_OFFICER = "field_officer"
    PROJECT_MANAGER = "project_manager"
    ME_SPECIALIST = "me_specialist"  # Monitoring & Evaluation
    ORG_ADMIN = "org_admin"
    PLATFORM_ADMIN = "platform_admin"


class User(Base):
    """System users with role-based access control."""
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    full_name_ar = Column(String(255), nullable=True)  # Arabic name
    role = Column(Enum(UserRole), nullable=False, default=UserRole.FIELD_OFFICER)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    phone = Column(String(50), nullable=True)
    preferred_language = Column(String(10), default="en")  # en | ar
    last_login = Column(DateTime, nullable=True)
    failed_login_attempts = Column(String(10), default="0")
    permissions = Column(JSON, default=dict)  # Granular permission overrides
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    organization_memberships = relationship("OrganizationMember", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")
    hitl_reviews = relationship("HITLReview", back_populates="reviewer")

    def __repr__(self):
        return f"<User {self.email} ({self.role.value})>"
