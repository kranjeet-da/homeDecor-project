from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import Mapped
from datetime import datetime
from app.db.session import Base  # Adjusted import to match your project structure
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = Column(Integer, primary_key=True, index=True)
    username: Mapped[str] = Column(String(100), unique=True, nullable=False)
    email: Mapped[str] = Column(String(100), unique=True, nullable=False)
    hashed_password: Mapped[str] = Column(String(255), nullable=False)
    role: Mapped[str] = Column(String(50), default="user")
    ideas = relationship(
        "Idea",
        back_populates="owner"
    )

class Idea(Base):
    __tablename__ = 'ideas'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    owner = relationship("User", back_populates="ideas")
    
