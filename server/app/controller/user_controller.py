from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService
from app.schemas.user import (
    UserCreate,
    UserResponse,
)
from app.core.security import create_access_token

class UserController:
    
    async def register_user(
        self,
        user: UserCreate,
        db:AsyncSession
    ) -> UserResponse:
        repo = UserRepository(db)
        service = UserService(repo)

        user = await service.create_user(
            email=user.email,
            password=user.password
        )

        return UserResponse.model_validate(user)
    
    async def login_user(
        self,
        user: UserCreate,
        db:AsyncSession
    ):
        repo = UserRepository(db)
        service = UserService(repo)

        user = await service.login(
            email=user.email,
            password=user.password
        )

        access_token = create_access_token(
            data={"sub":str(user.id)}
        )

        return {
            "message":"Login Successfull",
            "access_token":access_token,
            "token_type":"bearer"
        }