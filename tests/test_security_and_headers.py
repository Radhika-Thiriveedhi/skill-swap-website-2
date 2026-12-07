from app import create_app


def test_security_response_headers_and_error_handlers(client, test_user):
    res = client.get('/health')
    assert res.status_code == 200
    assert res.headers.get('X-Content-Type-Options') == 'nosniff'
    assert res.headers.get('X-Frame-Options') == 'SAMEORIGIN'
    assert res.headers.get('Referrer-Policy') == 'strict-origin-when-cross-origin'

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res_403 = client.get('/admin/')
    assert res_403.status_code == 403


def test_cookie_hardening_defaults():
    app = create_app('testing')
    assert app.config['TESTING'] is True
    assert app.config['SESSION_COOKIE_HTTPONLY'] is True
    assert app.config['SESSION_COOKIE_SAMESITE'] == 'Lax'


def test_change_password_rejects_mismatched_current_password(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.post('/profile/change-password', data={
        'current_password': 'wrongpassword',
        'new_password': 'newsecurepass123',
        'confirm_password': 'newsecurepass123',
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b'does not match' in res.data
