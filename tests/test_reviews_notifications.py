from datetime import datetime, timedelta
from extensions import db
from app.models.user import User
from app.models.session import Session
from app.models.review import Review
from app.models.notification import Notification


def test_add_review_and_average_rating(client, test_user, app):
    with app.app_context():
        mentor = User(full_name='Mentor M', username='mentor_m', email='mentor_m@example.com')
        mentor.set_password('password123')
        db.session.add(mentor)
        db.session.commit()
        sess = Session(
            mentor_id=mentor.id, learner_id=test_user.id,
            skill_name='Figma', scheduled_at=datetime.utcnow() - timedelta(days=1),
            status='completed'
        )
        db.session.add(sess)
        db.session.commit()
        sess_id, mentor_id = sess.id, mentor.id

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    resp = client.post(f'/reviews/add/{sess_id}', data={
        'rating': '5',
        'tags': 'Clear, Patient',
        'comment': 'Wonderful hands-on guidance throughout the session!'
    }, follow_redirects=True)
    assert resp.status_code == 200
    with app.app_context():
        m = db.session.get(User, mentor_id)
        assert m.average_rating() == 5.0
        assert Review.query.count() == 1


def test_notifications_mark_all_read(client, test_user, app):
    with app.app_context():
        n = Notification(user_id=test_user.id, title='Hello', message='Test alert', notification_type='system')
        db.session.add(n)
        db.session.commit()

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    resp = client.post('/notifications/read-all', follow_redirects=True)
    assert resp.status_code == 200
    with app.app_context():
        assert db.session.get(User, test_user.id).unread_notifications_count() == 0



def test_notifications_unread_count_api(client, test_user, app):
    from app.services.notification_service import NotificationService
    with app.app_context():
        NotificationService.create_notification(test_user.id, "Welcome", "Hello SkillSwap")

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.get('/notifications/api/unread-count')
    assert res.status_code == 200
    assert res.get_json()['unread_count'] == 1
