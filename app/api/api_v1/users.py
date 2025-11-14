from fastapi import APIRouter, Depends
from app.schemas.user import UserRead
from app.deps import get_current_user

router = APIRouter()


@router.get("/me", response_model=UserRead)
async def read_own_user(current_user=Depends(get_current_user)):
    return current_user
