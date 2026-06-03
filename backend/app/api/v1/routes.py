from xml.parsers.expat import model
from xxlimited import new
from fastapi import (APIRouter, HTTPException, status, Depends)
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import (select, func)
from sqlalchemy.ext.asyncio import (AsyncSession,)
from typing import Annotated
from datetime import timedelta
from app.db.session import get_db
from app.models.idea import User
from app.api.v1.schemas import (Idea, UserCreate, UserPrivate, IdeaCreate, TokenSchema, IdeaResponse, UserResponse, UserPublic)
from  app.services.auth import (
    hash_password, 
    verify_password, 
    create_access_token, 
    verify_access_token, 
    oauth2_scheme
    )


from app.core.config import settings


router = APIRouter()


@router.post("/users", response_model=UserPrivate, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(func.lower(User.username) == user.username.lower()),)
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")  

    result = await db.execute(select(User).where(func.lower(User.email) == user.email.lower()),)
    existing_email = result.scalars().first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")
    
    hashed_password = hash_password(user.password)
    new_user = User(
        username=user.username,
        email=user.email.lower(),
        hashed_password=hashed_password(user.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.post("/token", response_model=TokenSchema)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(func.lower(User.email) == form_data.username.lower()))
    user = result.scalars().first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials", headers={"WWW-Authenticate": "Bearer"})

    access_token_expiry = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": user.id}, expires_delta=access_token_expiry)
    return TokenSchema(access_token=access_token, token_type="bearer")


@router.get("/me", response_model=UserPrivate)
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]):
    print("TOKEN:", token)
    user_id = await verify_access_token(token)
    print("USER ID:", user_id)
    if user_id is None: 
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token") 
    
    try:
        user_id_int = int(user_id)  
    except (TypeError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token", headers={"WWW-Authenticate": "Bearer"})

    result = await db.execute(select(User).where(User.id == user_id_int))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found", headers={"WWW-Authenticate": "Bearer"})

    return user

@router.get("/{user_id}", response_model=UserPublic)
async def get_user_profile(user_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/{user_id}/profile", response_model=list[IdeaResponse])
async def get_user_profile(user_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    result = await db.execute(select(Idea).where(Idea.user_id == user_id).order_by( Idea.created_at.desc()))
    user.ideas = result.scalars().all()
    return user


@router.patch("/{user_id}", response_model=UserPrivate)
async def update_user_profile(user_id: int, user_update: UserUpdate, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if user_update.username is not None and user_update.username.lower() != user.username.lower():
        result = await db.execute(select(User).where(func.lower(User.username) == user_update.username.lower()))
        existing_user = result.scalars().first()
        if existing_user:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")
    if user_update.email is not None and user_update.email.lower() != user.email.lower():
        result = await db.execute(select(User).where(func.lower(User.email) == user_update.email.lower()))
        existing_email = result.scalars().first()
        if existing_email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")
    if user_update.username is not None:        
        user.username = user_update.username
        
    if user_update.email is not None:
        user.email = user_update.email.lower()
        
    await db.commit()
    await db.refresh(user)
    return user
    

@router.post("/ideas/", response_model=IdeaResponse)
async def create_idea(idea: IdeaCreate, db: Session = Depends(get_db)):
    db_idea = await Idea(**idea.dict())
    db.add(db_idea)
    db.commit()
    db.refresh(db_idea)
    return db_idea

@router.get("/ideas/", response_model=list[IdeaResponse])
async def read_ideas(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    ideas = await db.query(Idea).offset(skip).limit(limit).all()
    return ideas

@router.get("/ideas/{idea_id}", response_model=IdeaResponse)
async def read_idea(idea_id: int, db: Session = Depends(get_db)):
    print(f"Fetching idea with ID: {type(idea_id)}")
    idea = await db.query(Idea).filter(Idea.id == str(idea_id)).first()
    if idea is None:
        raise HTTPException(status_code=404, detail="Idea not found")
    print(idea)
    return idea

@router.get("/ideas/{name}/items", response_model=IdeaResponse)
async def read_idea(name: str, db: Session = Depends(get_db)):
    print(f"Fetching idea with title: {type(name)}")
    idea = await db.query(Idea).filter(Idea.title == name).all()
    if not idea:
        raise HTTPException(status_code=404, detail="Idea not found")
    print(idea)
    return idea