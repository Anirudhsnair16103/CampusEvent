from flask_sqlalchemy import SQLAlchemy
from datetime import date

db = SQLAlchemy()

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    event_date = db.Column(db.String(10), nullable=False)   # MUST be event_date, not date
    location = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.Date, default=date.today)      # This is correct

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "event_date": self.event_date,
            "location": self.location,
            "created_at": self.created_at.strftime('%Y-%m-%d') if self.created_at else None
        }
