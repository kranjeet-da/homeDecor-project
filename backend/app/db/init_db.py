from app.db.session import engine, SessionLocal
from app.models.idea import Base, Idea

def init():
    Base.metadata.create_all(bind=engine)
    print("Tables created.")

def update_all_image_urls(new_url):
    db = SessionLocal()
    ideas = db.query(Idea).all()
    for idea in ideas:
        idea.image_url = new_url
    db.commit()
    db.close()
    print(f"All image_url fields updated to: {new_url}")

if __name__ == "__main__":
    init()
    # Example usage: uncomment to update all image URLs
    # update_all_image_urls("https://dummyimage.com/400x250/cccccc/000000&text=Updated+Image")
