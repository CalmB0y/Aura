from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from db.session import get_db
from schemas.photo import PhotoCreate, PhotoOut
from services import photo_service

router = APIRouter(prefix="/photo", tags=["photo"])

@router.post("/create", response_model=PhotoOut)
async def create_photo(photo: PhotoCreate, db: AsyncSession = Depends(get_db)):
    return await photo_service.create_photo(db, photo)
    

@router.get("/{photo_id}", response_model=PhotoOut)
async def get_photo(photo_id: UUID, db: AsyncSession = Depends(get_db)):
    return await photo_service.get_photo(db, photo_id)
    