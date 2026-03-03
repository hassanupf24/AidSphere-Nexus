"""
AidSphere Nexus - Audit Logger
Structured audit logging for all system activities.
"""
import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.audit import AuditLog, AuditAction


class AuditLogger:
    """Centralized audit logging service."""

    @staticmethod
    async def log(
        db: AsyncSession,
        action: AuditAction,
        resource_type: str,
        user_id: Optional[uuid.UUID] = None,
        organization_id: Optional[uuid.UUID] = None,
        resource_id: Optional[str] = None,
        description: Optional[str] = None,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None,
        request_path: Optional[str] = None,
        request_method: Optional[str] = None,
        response_status: Optional[str] = None,
        details: Optional[dict] = None,
        data_sensitivity: str = "internal",
    ) -> AuditLog:
        """Create an immutable audit log entry."""
        audit_entry = AuditLog(
            user_id=user_id,
            organization_id=organization_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            description=description,
            ip_address=ip_address,
            user_agent=user_agent,
            request_path=request_path,
            request_method=request_method,
            response_status=response_status,
            details=details or {},
            data_sensitivity=data_sensitivity,
        )
        db.add(audit_entry)
        await db.flush()
        return audit_entry

    @staticmethod
    async def log_sensitive_access(
        db: AsyncSession,
        user_id: uuid.UUID,
        resource_type: str,
        resource_id: str,
        reason: str,
        ip_address: Optional[str] = None,
    ) -> AuditLog:
        """Special audit entry for accessing sensitive/highly-sensitive data."""
        return await AuditLogger.log(
            db=db,
            action=AuditAction.SENSITIVE_ACCESS,
            resource_type=resource_type,
            user_id=user_id,
            resource_id=resource_id,
            description=f"Sensitive data accessed: {reason}",
            ip_address=ip_address,
            data_sensitivity="sensitive",
            details={"access_reason": reason},
        )

    @staticmethod
    async def log_hitl_decision(
        db: AsyncSession,
        user_id: uuid.UUID,
        action: AuditAction,
        module: str,
        resource_id: str,
        decision_notes: Optional[str] = None,
        override_details: Optional[dict] = None,
    ) -> AuditLog:
        """Audit entry for HITL approval/rejection/override decisions."""
        return await AuditLogger.log(
            db=db,
            action=action,
            resource_type=f"hitl_{module}",
            user_id=user_id,
            resource_id=resource_id,
            description=f"HITL {action.value} for {module}",
            details={
                "decision_notes": decision_notes,
                "override_details": override_details,
            },
            data_sensitivity="sensitive",
        )
