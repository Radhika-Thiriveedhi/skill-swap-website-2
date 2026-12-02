from datetime import datetime, timedelta
from extensions import db
from app.models.user import User
from app.models.session import Session

def _make_session(app, mentor, learner):
    with app.app_context():
        s = Session(
            mentor_id=mentor.id,
            learner_id=learner.id,
            skill_name='Python Basics',
            scheduled_at=datetime.utcnow() + timedelta(days=3),
            duration_minutes=60,
            session_type='online',
            meeting_link_or_location='https://meet.example.com',
            status='scheduled'
        )
        db.session.add(s)
        db.session.commit()
        return db.session.get(Session, s.id)

def _create_partner(app, username, email):
    with app.app_context():
        p = User(full_name="Session Partner", username=username, email=email, role="learner")
        p.set_password("password123")
        db.session.add(p)
        db.session.commit()
        return db.session.get(User, p.id)

def test_my_sessions_page(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.get('/sessions/')
    assert response.status_code == 200
    assert b"Learning Sessions" in response.data

def test_session_details_access(client, test_user, app):
    partner = _create_partner(app, "sess_partner", "sess_partner@example.com")
    sess = _make_session(app, test_user, partner)
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.get(f'/sessions/{sess.id}')
    assert response.status_code == 200
    assert b"Python Basics" in response.data

def test_session_complete(client, test_user, app):
    partner = _create_partner(app, "comp_partner", "comp_partner@example.com")
    sess = _make_session(app, test_user, partner)
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.post(f'/sessions/complete/{sess.id}', follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        updated = db.session.get(Session, sess.id)
        assert updated.status == 'completed'


def test_scheduling_rejects_past_date(app, test_user):
    import pytest
    from app.services.scheduling_service import SchedulingService
    partner = _create_partner(app, 'past_partner', 'past@example.com')
    with app.app_context():
        with pytest.raises(ValueError, match='past'):
            SchedulingService.schedule_session(
                mentor_id=test_user.id,
                learner_id=partner.id,
                skill_name='Git',
                scheduled_at=datetime.utcnow() - timedelta(hours=2)
            )
