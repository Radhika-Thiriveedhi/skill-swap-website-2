def test_dashboard_api_summary_requires_login(client):
    res = client.get('/dashboard/api/summary')
    assert res.status_code == 302


def test_dashboard_api_summary_authenticated(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.get('/dashboard/api/summary')
    assert res.status_code == 200
    data = res.get_json()
    assert data['offered_skills'] == 0
    assert data['completed_sessions'] == 0
