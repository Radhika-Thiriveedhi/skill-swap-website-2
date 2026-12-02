from datetime import datetime
from extensions import db

class Notification(db.Model):
    """User in-app notifications."""
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    title = db.Column(db.String(120), nullable=False)
    message = db.Column(db.Text, nullable=False)
    link = db.Column(db.String(255), default='')
    notification_type = db.Column(db.String(30), default='system')  # request, session, review, system
    is_read = db.Column(db.Boolean, default=False, index=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Notification {self.id} for User {self.user_id}: {self.title}>'


class Report(db.Model):
    """Reports of inappropriate content or behavior for admin moderation."""
    __tablename__ = 'reports'

    id = db.Column(db.Integer, primary_key=True)
    reporter_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    reported_user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    reason = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text, default='')
    status = db.Column(db.String(20), default='pending', index=True)  # pending, reviewed, dismissed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Report {self.id}: Reporter {self.reporter_id} against {self.reported_user_id}>'
