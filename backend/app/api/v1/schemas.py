from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional

class IdeaBase(BaseModel):
    title: str
    description: str
    image_url: str
    

class IdeaCreate(IdeaBase):
    pass

class IdeaUpdate(IdeaBase):
    pass

class Idea(IdeaBase):
    id: int

    class Config:
        orm_mode = True
        
class IdeaResponse(BaseModel):
    idea: Idea

class IdeaListResponse(BaseModel):
    ideas: List[Idea]
    


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=64
    )
    role: str = "user"
    
    
class LoginSchema(BaseModel):
    username: str
    password: str
    
    
class TokenSchema(BaseModel):
    access_token: str
    token_type: str
    

    
class UserPublic(BaseModel):
    id: int
    username: str
    email: str
    role: str

    class Config:
        orm_mode = True

class UserPrivate(UserPublic):
    email: EmailStr
    
class UserUpdate(BaseModel):
    username: Optional[str]= None
    email: Optional[EmailStr]= None
    password: Optional[str]= None





