from datetime import datetime
from extensions import db

class Review(db.Model):
    """Reviews and 1-5 star ratings given after learning sessions."""
    __tablename__ = 'reviews'

    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey('sessions.id', ondelete='CASCADE'), nullable=False, index=True)
    reviewer_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    reviewee_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    
    rating = db.Column(db.Integer, nullable=False)  # 1 to 5
    comment = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(255), default='')  # comma-separated tags e.g. "Patient, Clear, Great Tips"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Review {self.id}: {self.rating} stars from User {self.reviewer_id} to User {self.reviewee_id}>'
