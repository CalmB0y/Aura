from datetime import datetime
from typing import Optional, List, Any
from uuid import UUID
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    password: str
    

class UserLogin(BaseModel):
    phone: str
    password: str
    

class UserUpdate(BaseModel):
    phone: str
    password: str


class UserOut(BaseModel):
    user_id: UUID
    phone: Optional[str]
    email: Optional[EmailStr]
    password: str
    verified: Optional[bool] = False
    created_at: datetime
    updated_at: Optional[datetime]
    
    model_config = {
        "from_attributes": True
    }