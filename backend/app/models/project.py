"""
AidSphere Nexus - Project & Milestone Models
Tracks NGO project portfolios, budgets, timelines, and milestones.
"""
import uuid
import enum
from datetime import datetime, date
from sqlalchemy import (
    Column, String, DateTime, Enum, Text, ForeignKey, Float,
    Date, Integer, Boolean, JSON
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base


class ProjectStatus(str, enum.Enum):
    PLANNING = "planning"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CLOSED = "closed"


class FundingSource(str, enum.Enum):
    USAID = "usaid"
    WORLD_BANK = "world_bank"
    EU_COMMISSION = "eu_commission"
    UN_AGENCY = "un_agency"
    BILATERAL = "bilateral"
    PRIVATE = "private"
    OTHER = "other"


class Project(Base):
    """NGO project with budget, timeline, and funding tracking."""
    __tablename__ = "projects"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    organization_id = Column(UUID(as_uuid=True), ForeignKey("organizations.id"), nullable=False)
    name = Column(String(255), nullable=False, index=True)
    name_ar = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    description_ar = Column(Text, nullable=True)
    status = Column(Enum(ProjectStatus), default=ProjectStatus.PLANNING)
    funding_source = Column(Enum(FundingSource), nullable=True)
    total_budget = Column(Float, default=0.0)
    spent_budget = Column(Float, default=0.0)
    currency = Column(String(10), default="USD")
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    country = Column(String(100), nullable=True)
    region = Column(String(100), nullable=True)
    sector = Column(String(100), nullable=True)  # Health, Education, WASH, etc.
    target_beneficiaries = Column(Integer, default=0)
    sdg_alignment = Column(JSON, default=list)  # List of SDG numbers
    data_sensitivity = Column(String(50), default="internal")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    organization = relationship("Organization", back_populates="projects")
    milestones = relationship("ProjectMilestone", back_populates="project")
    kpi_metrics = relationship("KPIMetric", back_populates="project")
    beneficiaries = relationship("Beneficiary", back_populates="project")
    field_submissions = relationship("FieldSubmission", back_populates="project")
    risk_assessments = relationship("RiskAssessment", back_populates="project")

    @property
    def budget_utilization(self) -> float:
        """Budget utilization percentage."""
        if self.total_budget == 0:
            return 0.0
        return round((self.spent_budget / self.total_budget) * 100, 2)

    @property
    def is_overbudget(self) -> bool:
        return self.spent_budget > self.total_budget

    def __repr__(self):
        return f"<Project {self.name} ({self.status.value})>"


class MilestoneStatus(str, enum.Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    DELAYED = "delayed"
    AT_RISK = "at_risk"


class ProjectMilestone(Base):
    """Project milestones with risk scoring."""
    __tablename__ = "project_milestones"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False)
    name = Column(String(255), nullable=False)
    name_ar = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    status = Column(Enum(MilestoneStatus), default=MilestoneStatus.PENDING)
    due_date = Column(Date, nullable=True)
    completed_date = Column(Date, nullable=True)
    risk_score = Column(Float, default=0.0)  # 0-1 AI-generated risk score
    risk_confidence = Column(Float, default=0.0)  # Confidence of risk assessment
    weight = Column(Float, default=1.0)  # Relative importance
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="milestones")

    @property
    def is_overdue(self) -> bool:
        if self.due_date and self.status != MilestoneStatus.COMPLETED:
            return date.today() > self.due_date
        return False
