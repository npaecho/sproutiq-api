from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from datetime import datetime
from typing import Optional, List

class UserBase(BaseModel):
    username: EmailStr
    phone_number: Optional[str] = None

class UserCreate(UserBase):
    password: str

class UserInDB(UserBase):
    user_id: UUID
    password: str  # Hashed (encrypted at DB or app level per spec)
    recovery_codes: List[str]  # Encrypted
    totp_secret: Optional[str] = None  # Encrypted
    lockout_until: Optional[datetime] = None
    failed_attempts: int = 0

    model_config = {"from_attributes": True}

class UserResponse(UserBase):
    user_id: UUID
    is_2fa_enabled: bool = False

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None