from pydantic import Field
from pydantic import BaseModel,EmailStr

class UserCreate(BaseModel):
    email:EmailStr
    password:str = Field(min_length=8,max_length=72)

class UserResponse(BaseModel):
    id:int
    email: EmailStr

    class Config:
        from_attributes = True