from typing import Any, List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api import deps
from app.models.beneficiary import Beneficiary, BeneficiaryAssessment
from app.models.user import User
from app.schemas.beneficiary import (
    BeneficiaryCreate, BeneficiaryResponse,
    BeneficiaryAssessmentResponse
)

router = APIRouter()

@router.post("/", response_model=BeneficiaryResponse, status_code=status.HTTP_201_CREATED)
async def create_beneficiary(
    *,
    db: AsyncSession = Depends(deps.get_db),
    beneficiary_in: BeneficiaryCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create new beneficiary."""
    beneficiary_data = beneficiary_in.model_dump()
    beneficiary = Beneficiary(**beneficiary_data)
    
    # Simple masking for MVP
    if beneficiary.full_name:
        beneficiary.masked_name = beneficiary.full_name[:1] + "***"
        
    db.add(beneficiary)
    await db.commit()
    await db.refresh(beneficiary)
    return beneficiary


@router.get("/{beneficiary_id}", response_model=BeneficiaryResponse)
async def read_beneficiary(
    beneficiary_id: UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get beneficiary by ID."""
    result = await db.execute(select(Beneficiary).where(Beneficiary.id == beneficiary_id))
    beneficiary = result.scalars().first()
    if not beneficiary:
        raise HTTPException(status_code=404, detail="Beneficiary not found")
    return beneficiary


@router.get("/project/{project_id}", response_model=List[BeneficiaryResponse])
async def read_project_beneficiaries(
    project_id: UUID,
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get all beneficiaries for a project."""
    result = await db.execute(
        select(Beneficiary)
        .where(Beneficiary.project_id == project_id)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()
