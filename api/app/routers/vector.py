from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from db.session import get_db
from schemas.vector import VectorCreate, VectorOut
from services import vector_service

router = APIRouter(prefix="/vector", tags=["vector"])

@router.post("/create", response_model=VectorOut)
async def create_vector(vector: VectorCreate, db: AsyncSession = Depends(get_db)):
    return await vector_service.create_vector(db, vector)
    

@router.get("/{user_id}", response_model=VectorOut)
async def get_vector(user_id: UUID, db: AsyncSession = Depends(get_db)):
    return await vector_service.get_vector(db, user_id)
    