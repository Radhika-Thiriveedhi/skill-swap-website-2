from datetime import datetime
from extensions import db

class Session(db.Model):
    """Scheduled or completed peer learning sessions."""
    __tablename__ = 'sessions'

    id = db.Column(db.Integer, primary_key=True)
    request_id = db.Column(db.Integer, db.ForeignKey('skill_requests.id', ondelete='SET NULL'), nullable=True)
    mentor_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    learner_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    
    skill_name = db.Column(db.String(80), nullable=False)
    scheduled_at = db.Column(db.DateTime, nullable=False)
    duration_minutes = db.Column(db.Integer, default=60)
    session_type = db.Column(db.String(20), default='online')  # online, in-person
    meeting_link_or_location = db.Column(db.String(255), default='Google Meet')
    status = db.Column(db.String(20), default='scheduled', index=True)  # scheduled, completed, cancelled
    notes = db.Column(db.Text, default='')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship to reviews
    reviews = db.relationship('Review', backref='session', lazy='dynamic', cascade='all, delete-orphan')

    def is_past(self):
        return self.scheduled_at < datetime.utcnow()

    def __repr__(self):
        return f'<Session {self.id}: Mentor {self.mentor_id} with Learner {self.learner_id} for {self.skill_name}>'
