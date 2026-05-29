from fastapi import APIRouter, HTTPException
from app.api.v1.schemas import IdeaCreate, IdeaResponse
from app.models.idea import Idea
from app.db.session import get_db
from sqlalchemy.orm import Session
from fastapi import Depends

router = APIRouter()

@router.post("/ideas/", response_model=IdeaResponse)
def create_idea(idea: IdeaCreate, db: Session = Depends(get_db)):
    db_idea = Idea(**idea.dict())
    db.add(db_idea)
    db.commit()
    db.refresh(db_idea)
    return db_idea

@router.get("/ideas/", response_model=list[IdeaResponse])
def read_ideas(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    ideas = db.query(Idea).offset(skip).limit(limit).all()
    return ideas

@router.get("/ideas/{idea_id}", response_model=IdeaResponse)
def read_idea(idea_id: int, db: Session = Depends(get_db)):
    print(f"Fetching idea with ID: {type(idea_id)}")
    idea = db.query(Idea).filter(Idea.id == str(idea_id)).first()
    if idea is None:
        raise HTTPException(status_code=404, detail="Idea not found")
    return idea

@router.get("/ideas/{name}/items", response_model=IdeaResponse)
def read_idea(name: str, db: Session = Depends(get_db)):
    print(f"Fetching idea with title: {type(name)}")
    idea = db.query(Idea).filter(Idea.title == name).all()
    if idea is None:
        raise HTTPException(status_code=404, detail="Idea not found")
    return idea