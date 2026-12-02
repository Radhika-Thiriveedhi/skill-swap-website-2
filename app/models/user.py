from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db, login_manager

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    bio = db.Column(db.Text, default='')
    location = db.Column(db.String(120), default='')
    availability = db.Column(db.String(120), default='Flexible')
    avatar = db.Column(db.String(255), default='default-avatar.png')
    role = db.Column(db.String(20), default='learner')  # 'learner' or 'admin'
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    offered_skills = db.relationship('UserSkill', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    wanted_skills = db.relationship('WantedSkill', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    sent_requests = db.relationship('SkillRequest', foreign_keys='SkillRequest.sender_id', backref='sender', lazy='dynamic', cascade='all, delete-orphan')
    received_requests = db.relationship('SkillRequest', foreign_keys='SkillRequest.receiver_id', backref='receiver', lazy='dynamic', cascade='all, delete-orphan')
    
    sessions_as_mentor = db.relationship('Session', foreign_keys='Session.mentor_id', backref='mentor', lazy='dynamic', cascade='all, delete-orphan')
    sessions_as_learner = db.relationship('Session', foreign_keys='Session.learner_id', backref='learner', lazy='dynamic', cascade='all, delete-orphan')
    
    reviews_written = db.relationship('Review', foreign_keys='Review.reviewer_id', backref='reviewer', lazy='dynamic', cascade='all, delete-orphan')
    reviews_received = db.relationship('Review', foreign_keys='Review.reviewee_id', backref='reviewee', lazy='dynamic', cascade='all, delete-orphan')
    
    notifications = db.relationship('Notification', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    reports_submitted = db.relationship('Report', foreign_keys='Report.reporter_id', backref='reporter', lazy='dynamic', cascade='all, delete-orphan')
    reports_against = db.relationship('Report', foreign_keys='Report.reported_user_id', backref='reported_user', lazy='dynamic', cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    @property
    def is_admin(self):
        return self.role == 'admin'

    def average_rating(self):
        reviews = self.reviews_received.all()
        if not reviews:
            return 0.0
        return round(sum(r.rating for r in reviews) / len(reviews), 1)

    def total_reviews_count(self):
        return self.reviews_received.count()

    def completed_sessions_count(self):
        mentor_done = self.sessions_as_mentor.filter_by(status='completed').count()
        learner_done = self.sessions_as_learner.filter_by(status='completed').count()
        return mentor_done + learner_done

    def unread_notifications_count(self):
        return self.notifications.filter_by(is_read=False).count()

    def __repr__(self):
        return f'<User {self.username}>'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
