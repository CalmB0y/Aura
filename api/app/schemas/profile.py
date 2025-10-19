from datetime import date, datetime
from typing import Optional, List, Dict, Any
from uuid import UUID
from pydantic import BaseModel

class ProfileCreate(BaseModel):
    user_id: UUID
    name: str
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    city: Optional[str] = None
    bio: Optional[str] = None
    interests: Optional[Dict[str, Any]] = None
    photo_id: UUID


class ProfileUpdate(BaseModel):
    name: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    city: Optional[str] = None
    bio: Optional[str] = None
    interests: Optional[Dict[str, Any]] = None
    photo_id: Optional[UUID] = None
    updated_at: Optional[datetime] = datetime.utcnow()


class ProfileOut(BaseModel):
    profile_id: UUID
    user_id: UUID
    name: str
    birth_date: Optional[date]
    gender: Optional[str]
    city: Optional[str]
    bio: Optional[str]
    interests: Optional[Dict[str, Any]]
    photo_id: Optional[UUID]
    created_at: datetime
    updated_at: Optional[datetime]

    model_config = {
        "from_attributes": True
    }