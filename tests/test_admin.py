from extensions import db
from app.models.user import User
from app.models.notification import Report


def test_admin_requires_admin_role(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    resp = client.get('/admin/')
    assert resp.status_code == 403


def test_admin_dashboard_access(client, test_admin):
    client.post('/auth/login', data={'email': test_admin.email, 'password': 'adminpass123'})
    resp = client.get('/admin/')
    assert resp.status_code == 200
    assert b'Community Management' in resp.data


def test_admin_toggle_user_and_report(client, test_admin, test_user, app):
    with app.app_context():
        rep = Report(reporter_id=test_admin.id, reported_user_id=test_user.id, reason='Spam', details='Test moderation item')
        db.session.add(rep)
        db.session.commit()
        rep_id = rep.id

    client.post('/auth/login', data={'email': test_admin.email, 'password': 'adminpass123'})
    r1 = client.post(f'/admin/users/toggle-active/{test_user.id}', follow_redirects=True)
    assert r1.status_code == 200
    r2 = client.post(f'/admin/reports/status/{rep_id}/reviewed', follow_redirects=True)
    assert r2.status_code == 200
    with app.app_context():
        assert db.session.get(User, test_user.id).is_active is False
        assert db.session.get(Report, rep_id).status == 'reviewed'
