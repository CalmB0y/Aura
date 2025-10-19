from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from db.models import User
from schemas.user import UserCreate, UserOut


async def create_user(db: AsyncSession, user: UserCreate) -> UserOut:
    result = await db.execute(
        select(User).where(
            (User.phone == user.phone) | ((User.email == user.email) & (User.email.isnot(None)))
        )
    )
    
    existing_user = result.scalar_one_or_none()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с данным номером телефона или email уже существует."
        )

    # Создаем пользователя
    new_user = User(phone=user.phone, email=user.email, password=user.password)

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return UserOut.from_orm(new_user)


async def get_user(db: AsyncSession, user_id: UUID) -> UserOut:
    result = await db.execute(select(User).where(User.user_id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с id={user_id} не найден."
        )

    return UserOut.from_orm(user)
