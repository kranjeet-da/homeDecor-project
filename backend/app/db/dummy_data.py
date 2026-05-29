from app.models.idea import Idea
from app.db.session import SessionLocal

DUMMY_IDEAS = [
    {
        "title": "Cozy Minimal Living Room",
        "description": "Neutral tones, warm lighting, layered textures.",
        "image_url": "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=400&q=80",
    },
    {
        "title": "Scandinavian Bedroom",
        "description": "Light wood, clean lines, minimal clutter.",
        "image_url": "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=400&q=80",
    },
    {
        "title": "Industrial Loft Kitchen",
        "description": "Exposed brick, metal fixtures, open shelving.",
        "image_url": "https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=400&q=80",
    },
    {
        "title": "Bohemian Reading Nook",
        "description": "Colorful textiles, plants, floor cushions.",
        "image_url": "https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=400&q=80",
    },
    {
        "title": "Modern Home Office",
        "description": "Ergonomic furniture, natural light, minimal decor.",
        "image_url": "https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Rustic Dining Room",
        "description": "Wooden table, vintage chairs, farmhouse accents.",
        "image_url": "https://images.unsplash.com/photo-1503389152951-9c3a9c8e0b8e?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Minimalist Bathroom",
        "description": "White tiles, floating vanity, glass shower.",
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Mid-century Modern Living",
        "description": "Retro furniture, geometric patterns, bold colors.",
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Classic Entryway",
        "description": "Statement mirror, console table, fresh flowers.",
        "image_url": "https://images.unsplash.com/photo-1465101178521-c1a9136a3c8b?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Urban Jungle Balcony",
        "description": "Potted plants, outdoor rug, string lights.",
        "image_url": "https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Elegant Master Suite",
        "description": "Plush bedding, accent wall, chandelier.",
        "image_url": "https://images.unsplash.com/photo-1505691938895-1758d7feb511?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Kids' Playroom",
        "description": "Bright colors, storage bins, creative corners.",
        "image_url": "https://images.unsplash.com/photo-1503676382389-4809596d5290?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Outdoor Patio Retreat",
        "description": "Wicker furniture, fire pit, cozy blankets.",
        "image_url": "https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Contemporary Kitchen",
        "description": "Quartz countertops, sleek cabinets, pendant lights.",
        "image_url": "https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Artistic Studio",
        "description": "Easel, art supplies, inspiring decor.",
        "image_url": "https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Vintage Guest Room",
        "description": "Antique bed, floral wallpaper, lace curtains.",
        "image_url": "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Spa-Inspired Bathroom",
        "description": "Soaking tub, candles, bamboo accents.",
        "image_url": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Colorful Teen Bedroom",
        "description": "Gallery wall, bold bedding, study nook.",
        "image_url": "https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Farmhouse Kitchen",
        "description": "Apron sink, open shelves, rustic wood.",
        "image_url": "https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=400&q=80",
    },
    {        
        "title": "Luxury Walk-in Closet",
        "description": "Built-in shelves, full-length mirror, seating.",
        "image_url": "https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?auto=format&fit=crop&w=400&q=80",
    },
]

def clear_ideas():
    db = SessionLocal()
    db.query(Idea).delete()
    db.commit()
    db.close()

def insert_dummy_ideas():
    db = SessionLocal()
    for idea_data in DUMMY_IDEAS:
        idea = Idea(**idea_data)
        db.add(idea)
    db.commit()
    db.close()

if __name__ == "__main__":
    clear_ideas()  # Clear table before inserting to ensure sync
    insert_dummy_ideas()
    print("Dummy ideas inserted and synced with DUMMY_IDEAS.")
#             idea = Idea(**idea_data)
#             db.add(idea)
#     db.commit()
#     db.close()

if __name__ == "__main__":
    insert_dummy_ideas()
    print("Dummy ideas inserted.")
