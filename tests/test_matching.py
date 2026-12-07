from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill
from app.services.matching_service import MatchingService


def _mk_user(username, email, name='User'):
    u = User(full_name=name, username=username, email=email, role='learner')
    u.set_password('password123')
    db.session.add(u)
    db.session.commit()
    return u


def test_mutual_swap_scores_highest(app):
    with app.app_context():
        u1 = _mk_user('m1', 'm1@example.com', 'Alice')
        u2 = _mk_user('m2', 'm2@example.com', 'Bob')
        u3 = _mk_user('m3', 'm3@example.com', 'Carol')
        db.session.add_all([
            UserSkill(user_id=u1.id, skill_name='Python', category='Programming & Tech'),
            WantedSkill(user_id=u1.id, skill_name='Figma', category='Design & Creative'),
            UserSkill(user_id=u2.id, skill_name='Figma', category='Design & Creative'),
            WantedSkill(user_id=u2.id, skill_name='Python', category='Programming & Tech'),
            UserSkill(user_id=u3.id, skill_name='Figma', category='Design & Creative'),
        ])
        db.session.commit()
        matches = MatchingService.get_matches_for_user(u1)
        assert len(matches) == 2
        assert matches[0]['user'].id == u2.id
        assert matches[0]['match_type'] == 'Mutual Skill Swap'
        assert matches[0]['score'] >= 80
        assert matches[1]['user'].id == u3.id
        assert matches[1]['match_type'] == 'Mentor Match'


def test_category_affinity_match(app):
    with app.app_context():
        u1 = _mk_user('c1', 'c1@example.com', 'Dan')
        u2 = _mk_user('c2', 'c2@example.com', 'Eva')
        db.session.add_all([
            UserSkill(user_id=u1.id, skill_name='Guitar', category='Music & Audio'),
            UserSkill(user_id=u2.id, skill_name='Piano', category='Music & Audio'),
        ])
        db.session.commit()
        matches = MatchingService.get_matches_for_user(u1)
        assert len(matches) == 1
        assert matches[0]['match_type'] == 'Category Affinity'
        assert 35 <= matches[0]['score'] <= 50



def test_matching_none_user_returns_empty(app):
    with app.app_context():
        assert MatchingService.get_matches_for_user(None) == []



def test_matching_user_without_skills_returns_empty(app):
    with app.app_context():
        u = _mk_user('empty_u', 'empty_u@example.com', 'Empty User')
        assert MatchingService.get_matches_for_user(u) == []


def test_unauthenticated_and_learner_only_matching_boundaries(app):
    with app.app_context():
        u1 = _mk_user('lm1', 'lm1@example.com', 'LearnerOne')
        u2 = _mk_user('lm2', 'lm2@example.com', 'MentorTwo')
        db.session.add_all([
            WantedSkill(user_id=u1.id, skill_name='SQL', category='Programming & Tech'),
            UserSkill(user_id=u2.id, skill_name='SQL', category='Programming & Tech'),
        ])
        db.session.commit()
        matches = MatchingService.get_matches_for_user(u1)
        assert len(matches) == 1
        assert matches[0]['match_type'] == 'Mentor Match'
