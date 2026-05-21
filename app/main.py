from fastapi import FastAPI, Depends

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.routers import auth
from fastapi import status



app = FastAPI()

app.include_router(
    auth.router,
    prefix="/auth",
    tags=["auth"]
)

@app.get("/")
async def root():

    return {
        "status": "ok"
    }


@app.get("/health/db")
async def db_health(
    db: AsyncSession = Depends(get_db)
):
    print("checking...")
    result = await db.execute(
        text("SELECT 1")
    )

    return {
        "database": result.scalar()
    }