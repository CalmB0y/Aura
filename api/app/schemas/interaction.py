from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID
from pydantic import BaseModel, EmailStr

class InteractionCreate(BaseModel):
    user_id: UUID
    profile_id: UUID
    action: str
    comment: Optional[str] = None
    

class InteractionOut(BaseModel):
    interaction_id: UUID
    user_id: UUID
    profile_id: UUID
    action: str
    comment: Optional[str]
    created_at: datetime

    model_config = {
        "from_attributes": True
    }