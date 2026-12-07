from datetime import datetime, timedelta
from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill
from app.models.skill_request import SkillRequest
from app.models.session import Session
from app.models.review import Review
from app.services.matching_service import MatchingService
from app.services.scheduling_service import SchedulingService


def test_end_to_end_peer_skill_exchange_lifecycle(app, client):
    """Verify complete 2-user exchange lifecycle from skill creation through review & stats."""
    with app.app_context():
        u1 = User(full_name='Maya Mentor', username='maya_e2e', email='maya_e2e@example.com', role='learner')
        u1.set_password('password123')
        u2 = User(full_name='Liam Learner', username='liam_e2e', email='liam_e2e@example.com', role='learner')
        u2.set_password('password123')
        db.session.add_all([u1, u2])
        db.session.commit()

        db.session.add_all([
            UserSkill(user_id=u1.id, skill_name='Python', category='Programming & Tech'),
            WantedSkill(user_id=u1.id, skill_name='Figma', category='Design & Creative'),
            UserSkill(user_id=u2.id, skill_name='Figma', category='Design & Creative'),
            WantedSkill(user_id=u2.id, skill_name='Python', category='Programming & Tech'),
        ])
        db.session.commit()

        matches = MatchingService.get_matches_for_user(u1)
        assert len(matches) == 1
        assert matches[0]['match_type'] == 'Mutual Skill Swap'
        assert matches[0]['score'] >= 80
        u1_id, u2_id = u1.id, u2.id

    # Learner sends request to Mentor
    client.post('/auth/login', data={'email': 'liam_e2e@example.com', 'password': 'password123'})
    client.post(f'/requests/send/{u1_id}', data={
        'requested_skill_name': 'Python',
        'offered_skill_name': 'Figma',
        'message': 'Happy to exchange Figma UI lessons for Python fundamentals!',
    }, follow_redirects=True)
    client.get('/auth/logout')

    # Mentor accepts request and schedules session
    client.post('/auth/login', data={'email': 'maya_e2e@example.com', 'password': 'password123'})
    with app.app_context():
        req = SkillRequest.query.filter_by(sender_id=u2_id, receiver_id=u1_id).first()
        assert req is not None and req.status == 'pending'
        req_id = req.id

    client.post(f'/requests/respond/{req_id}/accept', data={'response_message': 'Let us schedule!'}, follow_redirects=True)
    future_dt = (datetime.utcnow() + timedelta(days=3)).strftime('%Y-%m-%dT%H:%M')
    res_sched = client.post(f'/sessions/schedule?request_id={req_id}&partner_id={u2_id}', data={
        'partner_id': str(u2_id),
        'my_role': 'mentor',
        'skill_name': 'Python',
        'scheduled_at': future_dt,
        'duration_minutes': '60',
        'session_type': 'online',
        'meeting_link_or_location': 'https://meet.example.com/e2e',
        'notes': 'Bring starter code',
    }, follow_redirects=True)
    assert res_sched.status_code == 200

    with app.app_context():
        sess = Session.query.filter_by(mentor_id=u1_id, learner_id=u2_id).first()
        assert sess is not None and sess.status == 'scheduled'
        sess_id = sess.id

    # Mark session completed & learner reviews mentor
    client.post(f'/sessions/complete/{sess_id}', follow_redirects=True)
    client.get('/auth/logout')

    client.post('/auth/login', data={'email': 'liam_e2e@example.com', 'password': 'password123'})
    client.post(f'/reviews/add/{sess_id}', data={
        'rating': '5',
        'tags': 'Patient, Structured',
        'comment': 'Crystal clear walkthrough of decorators and testing!',
    }, follow_redirects=True)

    stats = client.get('/api/stats').get_json()
    assert stats['completed_sessions'] >= 1
    rev_sum = client.get('/reviews/api/summary').get_json()
    assert rev_sum['total_reviews'] == 1
    assert rev_sum['average_rating'] == 5.0


def test_duplicate_review_blocked_and_session_cancellation(app, client):
    with app.app_context():
        m = User(full_name='DupM', username='dupm', email='dupm@example.com', role='learner')
        m.set_password('password123')
        l = User(full_name='DupL', username='dupl', email='dupl@example.com', role='learner')
        l.set_password('password123')
        db.session.add_all([m, l])
        db.session.commit()

        s_done = SchedulingService.schedule_session(
            mentor_id=m.id, learner_id=l.id, skill_name='SQL',
            scheduled_at=datetime.utcnow() + timedelta(days=2), scheduled_by_user=m,
        )
        SchedulingService.complete_session(s_done)
        s_sched = SchedulingService.schedule_session(
            mentor_id=m.id, learner_id=l.id, skill_name='Git',
            scheduled_at=datetime.utcnow() + timedelta(days=5), scheduled_by_user=m,
        )
        done_id, sched_id = s_done.id, s_sched.id

    client.post('/auth/login', data={'email': 'dupl@example.com', 'password': 'password123'})
    client.post(f'/reviews/add/{done_id}', data={'rating': '5', 'tags': 'Helpful', 'comment': 'Great SQL workshop!'}, follow_redirects=True)
    dup_resp = client.post(f'/reviews/add/{done_id}', data={'rating': '4', 'tags': 'Good', 'comment': 'Second try!'}, follow_redirects=True)
    assert b'already submitted' in dup_resp.data

    with app.app_context():
        assert Review.query.filter_by(session_id=done_id).count() == 1

    client.post(f'/sessions/cancel/{sched_id}', follow_redirects=True)
    with app.app_context():
        assert db.session.get(Session, sched_id).status == 'cancelled'
