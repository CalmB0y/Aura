from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID
from pydantic import BaseModel, EmailStr

class VectorCreate(BaseModel):
    user_id: UUID
    feature_vector: List[float]


class VectorOut(BaseModel):
    user_id: UUID
    feature_vector: List[float]

    model_config = {
        "from_attributes": True
    }