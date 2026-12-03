from extensions import db
from app.models.skill import UserSkill, WantedSkill

def test_add_skill(client, test_user, app):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    
    response = client.post('/skills/add', data={
        'skill_name': 'JavaScript',
        'category': 'Programming & Tech',
        'proficiency_level': 'Intermediate',
        'years_of_experience': 3,
        'description': 'Modern ES6+, React basics, and async JavaScript.'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"added to your teaching skills" in response.data

    with app.app_context():
        skill = UserSkill.query.filter_by(skill_name='JavaScript').first()
        assert skill is not None
        assert skill.user_id == test_user.id

def test_explore_skills_public(client):
    response = client.get('/skills/explore')
    assert response.status_code == 200
    assert b"Explore Community Skills" in response.data

def test_explore_skills_search(client, test_user, app):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    client.post('/skills/add', data={
        'skill_name': 'Go Programming',
        'category': 'Programming & Tech',
        'proficiency_level': 'Beginner',
        'years_of_experience': 1,
        'description': 'Learning Go basics and goroutines.'
    })
    response = client.get('/skills/explore?q=Go')
    assert response.status_code == 200
    assert b"Go Programming" in response.data

def test_add_wanted_skill(client, test_user, app):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    
    response = client.post('/skills/wanted/add', data={
        'skill_name': 'Watercolor Painting',
        'category': 'Design & Creative',
        'target_level': 'Beginner',
        'notes': 'Want to learn basic wet-on-wet techniques.'
    }, follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        wanted = WantedSkill.query.filter_by(skill_name='Watercolor Painting').first()
        assert wanted is not None


def test_explore_skills_level_filter(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    client.post('/skills/add', data={
        'skill_name': 'Rust Systems',
        'category': 'Programming & Tech',
        'proficiency_level': 'Expert',
        'years_of_experience': 5,
        'description': 'Memory safety and lifetimes.'
    })
    resp = client.get('/skills/explore?level=Expert')
    assert resp.status_code == 200
    assert b'Rust Systems' in resp.data



def test_edit_and_delete_own_skill(client, test_user, app):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    client.post('/skills/add', data={
        'skill_name': 'Draft Skill',
        'category': 'Design & Creative',
        'proficiency_level': 'Beginner',
        'years_of_experience': 1,
        'description': 'Initial desc'
    })
    with app.app_context():
        sid = UserSkill.query.filter_by(skill_name='Draft Skill').first().id

    res_edit = client.post(f'/skills/edit/{sid}', data={
        'skill_name': 'Updated Skill',
        'category': 'Design & Creative',
        'proficiency_level': 'Intermediate',
        'years_of_experience': 2,
        'description': 'Updated desc'
    }, follow_redirects=True)
    assert b'Updated Skill' in res_edit.data

    res_del = client.post(f'/skills/delete/{sid}', follow_redirects=True)
    assert b'removed from your skills' in res_del.data



def test_unauthorized_skill_edit_blocked(client, test_user, app):
    from app.models.user import User
    with app.app_context():
        s = UserSkill(user_id=test_user.id, skill_name='Protected Skill', category='Music & Audio')
        other = User(full_name='Other User', username='other_sk', email='other_sk@example.com', role='learner')
        other.set_password('password123')
        db.session.add_all([s, other])
        db.session.commit()
        sid = s.id

    client.post('/auth/login', data={'email': 'other_sk@example.com', 'password': 'password123'})
    res = client.post(f'/skills/delete/{sid}', follow_redirects=True)
    assert b'do not have permission' in res.data
