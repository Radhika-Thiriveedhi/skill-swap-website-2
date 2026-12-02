from datetime import datetime
from extensions import db

class Skill(db.Model):
    """Master repository of skills and categories."""
    __tablename__ = 'skills'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False, index=True)
    category = db.Column(db.String(60), nullable=False, index=True)
    description = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Skill {self.name}>'


class UserSkill(db.Model):
    """Skills a user is willing to teach / share."""
    __tablename__ = 'user_skills'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    skill_name = db.Column(db.String(80), nullable=False, index=True)
    category = db.Column(db.String(60), nullable=False, index=True)
    proficiency_level = db.Column(db.String(30), default='Intermediate')  # Beginner, Intermediate, Advanced, Expert
    years_of_experience = db.Column(db.Integer, default=1)
    description = db.Column(db.Text, default='')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<UserSkill {self.skill_name} by User {self.user_id}>'


class WantedSkill(db.Model):
    """Skills a user wants to learn."""
    __tablename__ = 'wanted_skills'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    skill_name = db.Column(db.String(80), nullable=False, index=True)
    category = db.Column(db.String(60), default='General')
    target_level = db.Column(db.String(30), default='Beginner')  # Beginner, Intermediate, Advanced
    notes = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<WantedSkill {self.skill_name} wanted by User {self.user_id}>'
