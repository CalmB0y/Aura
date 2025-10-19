from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status

from db.models import Interaction, Profile, User
from schemas.interaction import InteractionCreate, InteractionOut


async def create_interaction(db: AsyncSession, interaction: InteractionCreate) -> InteractionOut:
    result_user = await db.execute(select(User).where(User.user_id == interaction.user_id))
    user = result_user.scalar_one_or_none()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с id={interaction.user_id} не найден."
        )

    result_profile = await db.execute(select(Profile).where(Profile.profile_id == interaction.profile_id))
    profile = result_profile.scalar_one_or_none()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Профиль с id={interaction.profile_id} не найден."
        )

    new_interaction = Interaction(
        user_id=interaction.user_id,
        profile_id=interaction.profile_id,
        action=interaction.action,
        comment=interaction.comment
    )

    db.add(new_interaction)
    await db.commit()
    await db.refresh(new_interaction)

    return InteractionOut.from_orm(new_interaction)


async def get_interaction(db: AsyncSession, interaction_id: UUID) -> InteractionOut:
    result = await db.execute(select(Interaction).where(Interaction.interaction_id == interaction_id))
    interaction = result.scalar_one_or_none()

    if not interaction:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Взаимодействие с id={interaction_id} не найдено."
        )

    return InteractionOut.from_orm(interaction)
