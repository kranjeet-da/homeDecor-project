import asyncio
from sqlalchemy import select
from app.db.session import engine, SessionLocal
from app.models.idea import Base, Idea

async def init():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)  # Drop existing tables
    print("Tables created.")

async def update_all_image_urls(new_url):
    async with SessionLocal() as db:  # Use the async session directly instead of SessionLocal()
        result = await db.execute(select(Idea))
        ideas = result.scalars().all()
    for idea in ideas:
        idea.image_url = new_url
    await db.commit()
    await db.close()
    print(f"All image_url fields updated to: {new_url}")

if __name__ == "__main__":
    asyncio.run(init())
    # Example usage: uncomment to update all image URLs
    # update_all_image_urls("https://dummyimage.com/400x250/cccccc/000000&text=Updated+Image")
