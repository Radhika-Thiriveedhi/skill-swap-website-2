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



def test_skills_api_list_and_categories(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    client.post('/skills/add', data={
        'skill_name': 'Flask APIs',
        'category': 'Programming & Tech',
        'proficiency_level': 'Intermediate',
        'years_of_experience': 2,
        'description': 'REST API design'
    })
    res_list = client.get('/skills/api/list')
    assert res_list.status_code == 200
    assert any(s['skill_name'] == 'Flask APIs' for s in res_list.get_json())

    res_cats = client.get('/skills/api/categories')
    assert res_cats.status_code == 200
    assert 'Programming & Tech' in res_cats.get_json()['categories']


def test_skills_api_list_category_filter(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    client.post('/skills/add', data={
        'skill_name': 'Figma UI',
        'category': 'Design & Creative',
        'proficiency_level': 'Intermediate',
        'years_of_experience': 3,
        'description': 'Component systems'
    })
    res_design = client.get('/skills/api/list?category=Design+%26+Creative')
    assert res_design.status_code == 200
    assert any(s['skill_name'] == 'Figma UI' for s in res_design.get_json())
    assert client.get('/skills/api/list?category=Languages').get_json() == []
