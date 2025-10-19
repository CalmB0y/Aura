from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID
from pydantic import BaseModel

class PhotoCreate(BaseModel):
    user_id: UUID
    s3_url: str


class PhotoOut(BaseModel):
    photo_id: UUID
    user_id: UUID
    s3_url: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }