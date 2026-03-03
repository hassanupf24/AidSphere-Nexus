"""
AidSphere Nexus - Organization & Multi-Tenant Models
Supports multi-tenant data isolation for NGOs and development agencies.
"""
import uuid
import enum
from datetime import datetime
from sqlalchemy import (
    Column, String, Boolean, DateTime, Enum, Text, ForeignKey, Integer
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class OrgType(str, enum.Enum):
    NGO = "ngo"
    INGO = "ingo"
    GOVERNMENT = "government"
    DONOR = "donor"
    UN_AGENCY = "un_agency"
    DEVELOPMENT_AGENCY = "development_agency"


class Organization(Base):
    """Multi-tenant organization registry."""
    __tablename__ = "organizations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False, index=True)
    name_ar = Column(String(255), nullable=True)
    org_type = Column(Enum(OrgType), nullable=False)
    country = Column(String(100), nullable=True)
    region = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    description_ar = Column(Text, nullable=True)
    logo_url = Column(String(500), nullable=True)
    website = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)
    data_sensitivity_default = Column(String(50), default="internal")
    max_users = Column(Integer, default=50)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    members = relationship("OrganizationMember", back_populates="organization")
    projects = relationship("Project", back_populates="organization")

    def __repr__(self):
        return f"<Organization {self.name} ({self.org_type.value})>"


class OrganizationMember(Base):
    """Maps users to organizations with specific roles within the org."""
    __tablename__ = "organization_members"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    org_role = Column(String(100), default="member")
    is_primary = Column(Boolean, default=False)
    joined_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="organization_memberships")
    organization = relationship("Organization", back_populates="members")
