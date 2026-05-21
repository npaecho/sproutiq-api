from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
async def login():
    return {"message": "login"}

@router.post("/register")
async def register():
    return {"message": "register"}

@router.post("/verify-2fa")
async def verify_2fa():
    return {"message": "verify"}