from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from db.session import get_db
from schemas.interaction import InteractionCreate, InteractionOut
from services import interaction_service

router = APIRouter(prefix="/interaction", tags=["interaction"])

@router.post("/create", response_model=InteractionOut)
async def create_interaction(interaction: InteractionCreate, db: AsyncSession = Depends(get_db)):
    return await interaction_service.create_interaction(db, interaction)
    

@router.get("/{interaction_id}", response_model=InteractionOut)
async def get_interaction(interaction_id: UUID, db: AsyncSession = Depends(get_db)):
    return await interaction_service.get_interaction(db, interaction_id)
    