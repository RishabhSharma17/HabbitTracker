from fastapi import HTTPException,status,Depends
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError,jwt
from app.core.config import settings
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository


oauth2_schema = OAuth2PasswordBearer(tokenUrl="/users/login")

async def get_current_user(
    token: str = Depends(oauth2_schema),
    db: AsyncSession = Depends(get_db)
    ):
    
    credentials_execptions = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Inavlid authentication credentials",
    )

    try:
        payload = jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM],)
        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_execptions
        
    except JWTError:
        raise credentials_execptions

    repo = UserRepository(db)
    user = await repo.get_by_id(int(user_id))

    if user is None:
        raise credentials_execptions
    
    return user