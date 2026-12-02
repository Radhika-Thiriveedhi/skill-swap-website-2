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
