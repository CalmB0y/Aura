from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from db.models import Photo, User
from schemas.photo import PhotoCreate, PhotoOut


async def create_photo(db: AsyncSession, photo: PhotoCreate) -> PhotoOut:
    result = await db.execute(
        select(User).where(User.user_id == photo.user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с id={photo.user_id} не существует."
        )
    
    new_photo = Photo(user_id=photo.user_id, s3_url=photo.s3_url)

    db.add(new_photo)
    await db.commit()
    await db.refresh(new_photo)

    return PhotoOut.from_orm(new_photo)


async def get_photo(db: AsyncSession, photo_id: UUID) -> PhotoOut:
    result = await db.execute(select(Photo).where(Photo.photo_id == photo_id))
    photo = result.scalar_one_or_none()

    if not photo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Фото с id={photo_id} не найдено."
        )

    return PhotoOut.from_orm(photo)
