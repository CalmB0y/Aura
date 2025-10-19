from uuid import UUID
from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from fastapi import HTTPException, status

from db.models import Profile, Photo, User
from schemas.profile import ProfileCreate, ProfileUpdate, ProfileOut


async def create_profile(db: AsyncSession, profile: ProfileCreate) -> ProfileOut:
    result = await db.execute(
        select(Profile).where(
            (Profile.user_id == profile.user_id)
        )
    )
    
    existing_profile = result.scalar_one_or_none()
    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Профиль для данного пользователя уже существует."
        )
    
    result = await db.execute(select(User).where(User.user_id == profile.user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с id={profile.user_id} не найден."
        )

    result_photo = await db.execute(select(Photo).where(Photo.photo_id == profile.photo_id))
    photo = result_photo.scalar_one_or_none()
    if not photo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фото с id={profile.photo_id} не найдено."
        )

    new_profile = Profile(
        user_id=profile.user_id,
        name=profile.name,
        birth_date=profile.birth_date,
        gender=profile.gender,
        city=profile.city,
        bio=profile.bio,
        interests=profile.interests,
        photo_id=profile.photo_id
    )

    db.add(new_profile)
    await db.commit()
    await db.refresh(new_profile)

    return ProfileOut.from_orm(new_profile)


async def get_profile(db: AsyncSession, profile_id: UUID) -> ProfileOut:
    result = await db.execute(select(Profile).where(Profile.profile_id == profile_id))
    profile = result.scalar_one_or_none()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Профиль с id={profile_id} не найден."
        )

    return ProfileOut.from_orm(profile)


async def update_profile(db: AsyncSession, profile_id: UUID, data: ProfileUpdate) -> ProfileOut:
    result = await db.execute(select(Profile).where(Profile.profile_id == profile_id))
    profile = result.scalar_one_or_none()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Профиль с id={profile_id} не найден."
        )

    # Словарь только с полями, которые не None
    update_data: Dict[str, Any] = {k: v for k, v in data.dict().items() if v is not None}

    if "photo_id" in update_data:
        # Проверяем, что новое фото существует
        result_photo = await db.execute(select(Photo).where(Photo.photo_id == update_data["photo_id"]))
        photo = result_photo.scalar_one_or_none()
        if not photo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Фото с id={update_data['photo_id']} не найдено."
            )

    # Применяем изменения
    for field, value in update_data.items():
        setattr(profile, field, value)

    db.add(profile)
    await db.commit()
    await db.refresh(profile)

    return ProfileOut.from_orm(profile)
