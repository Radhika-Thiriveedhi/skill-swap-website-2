from app.models.user import User

def test_user_registration(client, app):
    response = client.post('/auth/register', data={
        'full_name': 'Bob Ross',
        'username': 'bob_painter',
        'email': 'bob@example.com',
        'location': 'Orlando, FL',
        'password': 'password123',
        'confirm_password': 'password123'
    }, follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        user = User.query.filter_by(username='bob_painter').first()
        assert user is not None
        assert user.check_password('password123')

def test_user_login_and_logout(client, test_user):
    # Login
    response = client.post('/auth/login', data={
        'email': 'alice@example.com',
        'password': 'password123'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Welcome back, Alice!" in response.data or b"Dashboard" in response.data

    # Logout
    logout_resp = client.get('/auth/logout', follow_redirects=True)
    assert logout_resp.status_code == 200
    assert b"safely signed out" in logout_resp.data

def test_login_invalid_password(client, test_user):
    response = client.post('/auth/login', data={
        'email': 'alice@example.com',
        'password': 'wrongpassword'
    }, follow_redirects=True)
    assert b"Invalid email or password" in response.data
