from typing import Generator, Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.core import security
from app.config import get_settings
from app.database import get_db
from app.models.user import User

settings = get_settings()

reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"/api/v1/login/access-token"
)

async def get_current_user(
    db: AsyncSession = Depends(get_db), token: str = Depends(reusable_oauth2)
) -> User:
    try:
        payload = security.decode_token(token)
        if not payload:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Could not validate credentials",
            )
        token_data = payload.get("sub")
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    
    result = await db.execute(select(User).where(User.id == token_data))
    user = result.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


async def get_current_active_superuser(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role.value not in ["platform_admin", "org_admin"]:
        raise HTTPException(
            status_code=400, detail="The user doesn't have enough privileges"
        )
    return current_user

async def get_current_org_admin(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role.value not in ["platform_admin", "org_admin"]:
        raise HTTPException(
            status_code=403, detail="Not enough permissions. Requires ORG_ADMIN."
        )
    return current_user

async def get_current_project_manager(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role.value not in ["platform_admin", "org_admin", "project_manager"]:
        raise HTTPException(
            status_code=403, detail="Not enough permissions. Requires PROJECT_MANAGER."
        )
    return current_user

