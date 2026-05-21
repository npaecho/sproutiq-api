from pydantic import (
    BaseModel,
    EmailStr,
    Field
)

from uuid import UUID


class UserBase(BaseModel):

    username: EmailStr


class UserCreate(UserBase):

    password: str = Field(
        min_length=8,
        max_length=64
    )


class UserLogin(BaseModel):

    username: EmailStr

    password: str


class UserResponse(UserBase):

    user_id: UUID

    is_active: bool

    model_config = {
        "from_attributes": True
    }


class Token(BaseModel):

    access_token: str

    token_type: str = "bearer"