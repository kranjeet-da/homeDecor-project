from multiprocessing.managers import Token
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.db import session
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import Base, engine, get_db
from app.models.idea import User
from app.api.v1.schemas import UserCreate, LoginSchema
# from app.services.auth import (
#     verify_password,
#     create_access_token
# )

from xml.parsers.expat import model
from xxlimited import new
from fastapi import APIRouter, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from sqlalchemy.exc import IntegrityError
from app.api.v1.schemas import IdeaCreate, UserCreate, UserPrivate, UserPublic, TokenSchema, IdeaResponse, UserUpdate
from app.models.idea import Idea, User
from app.db.session import get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from contextlib import asynccontextmanager

import app.models as models

from datetime import datetime, timedelta
from  app.services.auth import (
    hash_password, 
    verify_password, 
    create_access_token, 
    verify_access_token, 
    oauth2_scheme
    )

from app.core.config import settings

# app = FastAPI(title="Decor Ideas API (dev)")



@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

app = FastAPI(title="Decor Ideas API (dev)", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    # allow_origins=["*"],  # For development only; restrict in production
    allow_origins=[
        # "http://localhost:5173",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.post("/api/v1/users", response_model=UserPrivate, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(models.idea.User).where(func.lower(models.idea.User.username) == user.username.lower()),)
    existing_user = result.scalars().first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")  
    
    result = await db.execute(select(models.idea.User).where(func.lower(models.idea.User.email) == user.email.lower()),)
    existing_email = result.scalars().first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")

    hashed_pwd = hash_password(user.password)
    new_user = models.idea.User(
        username=user.username,
        email=user.email.lower(),
        hashed_password=hashed_pwd,
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


@app.post("/api/v1/token", response_model=TokenSchema)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(models.idea.User).where(func.lower(models.idea.User.username) == form_data.username.lower()))
    user = result.scalars().first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials", headers={"WWW-Authenticate": "Bearer"})

    access_token_expiry = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"sub": str(user.id)}, expires_delta=access_token_expiry)
    return TokenSchema(access_token=access_token, token_type="bearer")


@app.get("/api/v1/me", response_model=UserPrivate)
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Annotated[AsyncSession, Depends(get_db)]):
    print("TOKEN:", token)
    user_id = await verify_access_token(token)
    print("USER_ID:", user_id)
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

@app.get("/api/v1/users/{user_id}", response_model=UserPublic)
async def get_user_profile(user_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@app.get("/api/v1/{user_id}/profile", response_model=list[IdeaResponse])
async def get_user_profile(user_id: int, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalars().first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    result = await db.execute(select(Idea).where(Idea.user_id == user_id).order_by(Idea.created_at.desc()))
    user.ideas = result.scalars().all()
    return user


@app.patch("/api/v1/{user_id}", response_model=UserPrivate)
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
    


@app.get("/api/v1/ideas")
async def list_ideas(db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(
        text("SELECT id, title, description, image_url FROM ideas")
    )
    result = result.mappings().fetchall()
    if not result:
        return []
    return result

@app.get("/api/v1/ideas/{idea_id}")
async def get_idea(idea_id: str, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(
        text("SELECT id, title, description, image_url FROM ideas WHERE id = :id"),
        {"id": idea_id}
    )
    result = result.mappings().first()
    if result:
        return dict(result)
    raise HTTPException(status_code=404, detail="Idea not found")

@app.get("/api/v1/ideas/{name}/items")
async def get_idea_image(name: str, db: Annotated[AsyncSession, Depends(get_db)]):
    result = await db.execute(
        text("""
            SELECT 
                id,
                title,
                description,
                image_url
            FROM ideas
            WHERE lower(title) LIKE :title
        """),
        {"title": f"%{name.lower()}%"}
    )
    result = result.mappings().fetchall()
    if result:
        # Return a list of matching ideas (not dict(result), which is invalid for a list)
        print(list(result))
        return list(result)
    raise HTTPException(status_code=404, detail="Image not found")