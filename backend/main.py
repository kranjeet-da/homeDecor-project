from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.db import session
from fastapi import Depends
from sqlalchemy import text

app = FastAPI(title="Decor Ideas API (dev)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development only; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# SAMPLE_IDEAS = [
#     {"id": "1", "title": "Cozy Minimal Living Room", "description": "Neutral tones, warm lighting, layered textures."},
#     {"id": "2", "title": "Scandinavian Bedroom", "description": "Light wood, clean lines, minimal clutter."},
# ]

@app.get("/api/v1/ideas")
async def list_ideas(db: session = Depends(session.get_db)):
    result = db.execute(
        text("SELECT id, title, description, image_url FROM ideas")
    ).mappings().fetchall()
    if not result:
        return []
    return list(result)

@app.get("/api/v1/ideas/{idea_id}")
async def get_idea(idea_id: str, db: session = Depends(session.get_db)):
    result = db.execute(
        text("SELECT id, title, description, image_url FROM ideas WHERE id = :id"),
        {"id": idea_id}
    ).mappings().fetchone()
    if result:
        return dict(result)
    raise HTTPException(status_code=404, detail="Idea not found")

@app.get("/api/v1/ideas/{name}/items")
async def get_idea_image(name: str, db: session = Depends(session.get_db)):
    result = db.execute(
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
    ).mappings().fetchall()
    if result:
        # Return a list of matching ideas (not dict(result), which is invalid for a list)
        return list(result)
    raise HTTPException(status_code=404, detail="Image not found")