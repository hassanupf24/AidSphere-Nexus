"""
AidSphere Nexus - RBAC (Role-Based Access Control)
Granular permission checking with role hierarchy.
"""
from enum import Enum
from typing import Optional
from functools import wraps
from fastapi import HTTPException, status


class Permission(str, Enum):
    """Granular permissions for the system."""
    # Data viewing
    VIEW_OWN_PROJECT = "view_own_project"
    VIEW_ORG_DATA = "view_org_data"
    VIEW_ALL_DATA = "view_all_data"
    VIEW_SENSITIVE_DATA = "view_sensitive_data"
    VIEW_HIGHLY_SENSITIVE_DATA = "view_highly_sensitive_data"

    # Data editing
    EDIT_OWN_PROJECT = "edit_own_project"
    EDIT_ORG_DATA = "edit_org_data"
    EDIT_ALL_DATA = "edit_all_data"

    # AI/HITL
    APPROVE_AI_OUTPUT = "approve_ai_output"
    OVERRIDE_AI_DECISION = "override_ai_decision"

    # User management
    MANAGE_ORG_USERS = "manage_org_users"
    MANAGE_ALL_USERS = "manage_all_users"

    # System
    SYSTEM_ADMIN = "system_admin"
    VIEW_AUDIT_LOGS = "view_audit_logs"
    EXPORT_DATA = "export_data"
    MANAGE_THRESHOLDS = "manage_thresholds"


# Role-Permission mapping
ROLE_PERMISSIONS: dict[str, set[Permission]] = {
    "field_officer": {
        Permission.VIEW_OWN_PROJECT,
        Permission.EDIT_OWN_PROJECT,
    },
    "project_manager": {
        Permission.VIEW_OWN_PROJECT,
        Permission.VIEW_ORG_DATA,
        Permission.EDIT_OWN_PROJECT,
        Permission.APPROVE_AI_OUTPUT,
        Permission.MANAGE_THRESHOLDS,
    },
    "me_specialist": {
        Permission.VIEW_OWN_PROJECT,
        Permission.VIEW_ORG_DATA,
        Permission.VIEW_SENSITIVE_DATA,
        Permission.APPROVE_AI_OUTPUT,
        Permission.EXPORT_DATA,
    },
    "org_admin": {
        Permission.VIEW_OWN_PROJECT,
        Permission.VIEW_ORG_DATA,
        Permission.VIEW_SENSITIVE_DATA,
        Permission.VIEW_HIGHLY_SENSITIVE_DATA,
        Permission.EDIT_OWN_PROJECT,
        Permission.EDIT_ORG_DATA,
        Permission.APPROVE_AI_OUTPUT,
        Permission.OVERRIDE_AI_DECISION,
        Permission.MANAGE_ORG_USERS,
        Permission.VIEW_AUDIT_LOGS,
        Permission.EXPORT_DATA,
        Permission.MANAGE_THRESHOLDS,
    },
    "platform_admin": set(Permission),  # All permissions
}


def get_user_permissions(role: str, custom_permissions: Optional[dict] = None) -> set[Permission]:
    """
    Get effective permissions for a user based on role + custom overrides.
    Custom permissions can add or remove specific permissions.
    """
    base_permissions = ROLE_PERMISSIONS.get(role, set()).copy()

    if custom_permissions:
        # Add granted permissions
        for perm in custom_permissions.get("grant", []):
            try:
                base_permissions.add(Permission(perm))
            except ValueError:
                pass

        # Remove revoked permissions
        for perm in custom_permissions.get("revoke", []):
            try:
                base_permissions.discard(Permission(perm))
            except ValueError:
                pass

    return base_permissions


def check_permission(user_role: str, required_permission: Permission,
                     custom_permissions: Optional[dict] = None) -> bool:
    """Check if a user role has a specific permission."""
    user_permissions = get_user_permissions(user_role, custom_permissions)
    return required_permission in user_permissions


def require_permission(permission: Permission):
    """FastAPI dependency for requiring a specific permission."""
    def permission_checker(current_user=None):
        if current_user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authentication required"
            )
        if not check_permission(
            current_user.role.value,
            permission,
            current_user.permissions
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission denied: {permission.value} required"
            )
        return current_user
    return permission_checker
