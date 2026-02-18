from app.repositories.user_repository import UserRepository
from passlib.context import CryptContext
from fastapi import HTTPException,status

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def hash_password(self, password: str) -> str:
        return pwd_context.hash(password)
    
    def verify_password(self,plain:str,hashed:str) -> bool:
        return pwd_context.verify(plain,hashed)
    
    async def create_user(self,email:str,password:str):
        existing_user = await self.user_repo.get_by_email(email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        if len(password.encode("utf-8")) > 72:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Password exceeds 72 byte bcrypt limit"
            )
            
        hashed_password = self.hash_password(password)

        user = await self.user_repo.create(email,hashed_password)
        return user
    
    async def login(self,email:str,password:str):
        user = await self.user_repo.get_by_email(email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        if not self.verify_password(password,user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect password"
            )
        
        return user