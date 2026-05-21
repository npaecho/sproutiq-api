from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.models.user import User

from app.schemas.user import (
    UserCreate,
    UserLogin,
    Token
)


router = APIRouter()


@router.post("/register")
async def register_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):

    existing_user = await db.execute(
        select(User).where(
            User.username == user.username
        )
    )

    if existing_user.scalar():

        raise HTTPException(
            status_code=400,
            detail="Please check your email to finalize"
        )

    new_user = User(
        username=user.username,
        password_hash=hash_password(
            user.password
        )
    )

    db.add(new_user)

    await db.commit()

    await db.refresh(new_user)

    return {
        "message": "Please check your email to finalize",
        "user_id": str(new_user.user_id)
    }


@router.post(
    "/login",
    response_model=Token
)
async def login_user(
    user: UserLogin,
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(User).where(
            User.username == user.username
        )
    )

    db_user = result.scalar_one_or_none()

    if not db_user:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not verify_password(
        user.password,
        db_user.password_hash
    ):

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
        data={
            "sub": db_user.username,
            "user_id": str(db_user.user_id)
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }