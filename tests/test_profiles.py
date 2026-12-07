def test_view_public_profile(client, test_user):
    response = client.get(f'/profile/{test_user.username}')
    assert response.status_code == 200
    assert b"Alice Tester" in response.data
    assert b"Skills Offered to Teach" in response.data

def test_unauthenticated_profile_redirect(client):
    response = client.get('/profile/me', follow_redirects=False)
    assert response.status_code == 302
    assert '/auth/login' in response.headers['Location']

def test_edit_profile(client, test_user):
    # Log in first
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    
    response = client.post('/profile/edit', data={
        'full_name': 'Alice Updated',
        'location': 'New York, NY',
        'bio': 'A passionate mentor and fast learner.',
        'availability': 'Flexible',
        'submit': 'Save Profile Changes'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Alice Updated" in response.data


def test_cannot_report_own_profile(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.post(f'/profile/report/{test_user.id}', data={'reason': 'Spam', 'details': 'Self'}, follow_redirects=True)
    assert res.status_code == 200
    assert b'cannot report your own profile' in res.data
