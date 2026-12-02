import pytest
import sys
import os

# Add SkillSwap to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill

@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def test_user(app):
    with app.app_context():
        user = User(
            full_name="Alice Tester",
            username="alice_test",
            email="alice@example.com",
            location="Chicago, IL",
            role="learner"
        )
        user.set_password("password123")
        db.session.add(user)
        db.session.commit()
        return db.session.get(User, user.id)

@pytest.fixture
def test_admin(app):
    with app.app_context():
        admin = User(
            full_name="Admin Test",
            username="admin_test",
            email="admin_test@example.com",
            role="admin"
        )
        admin.set_password("adminpass123")
        db.session.add(admin)
        db.session.commit()
        return db.session.get(User, admin.id)
