from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from db.session import get_db
from schemas.profile import ProfileCreate, ProfileUpdate, ProfileOut
from services import profile_service

router = APIRouter(prefix="/profile", tags=["profile"])

@router.post("/create", response_model=ProfileOut)
async def create_profile(profile: ProfileCreate, db: AsyncSession = Depends(get_db)):
    return await profile_service.create_profile(db, profile)
    

@router.get("/{profile_id}", response_model=ProfileOut)
async def get_profile(profile_id: UUID, db: AsyncSession = Depends(get_db)):
    return await profile_service.get_profile(db, profile_id)
    
    
@router.patch("/{profile_id}", response_model=ProfileOut)
async def update_profile(profile_id: UUID, data: ProfileUpdate, db: AsyncSession = Depends(get_db)):
    return await profile_service.update_profile(db, profile_id, data)