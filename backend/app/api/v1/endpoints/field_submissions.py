from typing import Any, List
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.api import deps
from app.models.field_data import FieldSubmission
from app.models.user import User
from app.schemas.field_data import FieldSubmissionCreate, FieldSubmissionResponse

router = APIRouter()

@router.post("/", response_model=FieldSubmissionResponse, status_code=status.HTTP_201_CREATED)
async def create_submission(
    *,
    db: AsyncSession = Depends(deps.get_db),
    submission_in: FieldSubmissionCreate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Create a field submission."""
    submission = FieldSubmission(
        **submission_in.model_dump(),
        submitted_by_id=current_user.id
    )
    db.add(submission)
    await db.commit()
    await db.refresh(submission)
    return submission


@router.get("/{submission_id}", response_model=FieldSubmissionResponse)
async def read_submission(
    submission_id: UUID,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get field submission by ID."""
    result = await db.execute(select(FieldSubmission).where(FieldSubmission.id == submission_id))
    submission = result.scalars().first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    return submission
