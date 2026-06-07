from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from pydantic import BaseModel

from app.api import deps
from app.models.user import User
from app.agents.vulnerability_scoring_agent import VulnerabilityScoringAgent

router = APIRouter()

class VulnerabilityScoreRequest(BaseModel):
    beneficiaries: List[dict]

@router.post("/vulnerability/analyze")
async def analyze_vulnerability(
    *,
    db: AsyncSession = Depends(deps.get_db),
    request_in: VulnerabilityScoreRequest,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Analyze vulnerability of a list of beneficiaries."""
    agent = VulnerabilityScoringAgent()
    
    # Run the agent analysis
    result = await agent.analyze({"beneficiaries": request_in.beneficiaries})
    
    return {
        "agent_name": agent.name,
        "agent_version": agent.version,
        "output": result.model_dump()
    }
