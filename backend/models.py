from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Event(db.Model):
    __tablename__ = "event"  # table name
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    date = db.Column(db.String(50), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    image = db.Column(db.String(200), nullable=True)
    description = db.Column(db.Text, nullable=True)


def seed_events(app):
    with app.app_context():
        db.create_all()  # ✅ Create tables if they don't exist
        if Event.query.count() == 0:
            e1 = Event(
                title="Music Concert",
                date="2025-10-20",
                location="City Hall",
                category="Music",
                image="concert.jpg",
                description="An amazing music concert with live bands."
            )
            e2 = Event(
                title="Art Exhibition",
                date="2025-10-25",
                location="Art Gallery",
                category="Art",
                image="art.jpg",
                description="Explore modern art from local artists."
            )
            db.session.add_all([e1, e2])
            db.session.commit()
