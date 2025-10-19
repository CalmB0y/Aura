from uuid import UUID
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from db.models import Vector, User
from schemas.vector import VectorCreate, VectorOut


async def create_vector(db: AsyncSession, vector: VectorCreate) -> VectorOut:
    result_user = await db.execute(select(User).where(User.user_id == vector.user_id))
    user = result_user.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с id={vector.user_id} не найден."
        )

    result_vec = await db.execute(select(Vector).where(Vector.user_id == vector.user_id))
    existing_vector = result_vec.scalar_one_or_none()

    if existing_vector:
        # Обновляем существующий вектор
        existing_vector.feature_vector = vector.feature_vector
        db.add(existing_vector)
        await db.commit()
        await db.refresh(existing_vector)
        return VectorOut.from_orm(existing_vector)

    # Создаем новый вектор
    new_vector = Vector(user_id=vector.user_id, feature_vector=vector.feature_vector)
    db.add(new_vector)
    await db.commit()
    await db.refresh(new_vector)

    return VectorOut.from_orm(new_vector)


async def get_vector(db: AsyncSession, user_id: UUID) -> VectorOut:
    result = await db.execute(select(Vector).where(Vector.user_id == user_id))
    vector = result.scalar_one_or_none()

    if not vector:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Вектор для пользователя id={user_id} не найден."
        )

    return VectorOut.from_orm(vector)
