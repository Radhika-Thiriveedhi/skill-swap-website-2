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
