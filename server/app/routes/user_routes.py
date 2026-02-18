from fastapi import Depends
from app.db.session import get_db
from fastapi import APIRouter
from app.controller.user_controller import UserController
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import (
    UserCreate,
    UserResponse,
)

user_router = APIRouter(
    prefix="/users",
    tags=["Users"],
)

controller = UserController()

@user_router.post("/register",response_model=UserResponse)
async def register_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db),
):
    return await controller.register_user(
        db=db,
        user=user,
    )

@user_router.post("/login")
async def login_user(
    user: UserCreate,
    db: AsyncSession = Depends(get_db),
):
    return await controller.login_user(
        db=db,
        user=user,
    )

