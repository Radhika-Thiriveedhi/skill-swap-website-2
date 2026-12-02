from datetime import datetime
from extensions import db

class SkillRequest(db.Model):
    """Skill exchange proposals sent from one user to another."""
    __tablename__ = 'skill_requests'

    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    receiver_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    
    offered_skill_name = db.Column(db.String(80), nullable=False)
    requested_skill_name = db.Column(db.String(80), nullable=False)
    
    message = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='pending', index=True)  # pending, accepted, rejected, cancelled
    response_message = db.Column(db.Text, default='')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    sessions = db.relationship('Session', backref='request', lazy='dynamic', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<SkillRequest {self.id}: User {self.sender_id} -> User {self.receiver_id} ({self.status})>'
