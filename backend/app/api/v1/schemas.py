from pydantic import BaseModel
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

class IdeaListResponse(BaseModel):
    ideas: List[Idea]