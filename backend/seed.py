from models import db, Event, Category

def seed_data(app):
    with app.app_context():
        if Category.query.count() == 0:
            cat_music = Category(name="Music")
            cat_tech = Category(name="Technology")
            cat_art = Category(name="Art")
            db.session.add_all([cat_music, cat_tech, cat_art])
            db.session.commit()

            events = [
                Event(
                    title="Music Festival",
                    date="2025-10-15",
                    location="City Park",
                    description="Enjoy live performances from top artists.",
                    image="images/music_festival.jpg",
                    category_id=cat_music.id
                ),
                Event(
                    title="Tech Conference",
                    date="2025-11-05",
                    location="Convention Center",
                    description="Latest tech talks and workshops.",
                    image="images/tech_conference.jpg",
                    category_id=cat_tech.id
                ),
                Event(
                    title="Art Exhibition",
                    date="2025-12-01",
                    location="Art Gallery",
                    description="Modern and contemporary art from local artists.",
                    image="images/art_exhibition.jpg",
                    category_id=cat_art.id
                )
            ]
            db.session.add_all(events)
            db.session.commit()
