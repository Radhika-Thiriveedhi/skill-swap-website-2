def test_health_endpoint(client):
    res = client.get('/health')
    assert res.status_code == 200
    assert res.get_json() == {'status': 'ok', 'service': 'SkillSwap'}


def test_api_stats_endpoint(client, test_user):
    res = client.get('/api/stats')
    assert res.status_code == 200
    data = res.get_json()
    assert data['members'] >= 1
    assert 'completed_sessions' in data
