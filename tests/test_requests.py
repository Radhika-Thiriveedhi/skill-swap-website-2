from extensions import db
from app.models.user import User
from app.models.skill import UserSkill, WantedSkill
from app.models.skill_request import SkillRequest

def _create_partner(app, username, email):
    with app.app_context():
        partner = User(
            full_name="Partner User",
            username=username,
            email=email,
            role="learner"
        )
        partner.set_password("password123")
        db.session.add(partner)
        db.session.commit()
        return db.session.get(User, partner.id)

def test_send_request(client, test_user, app):
    partner = _create_partner(app, "partner_one", "partner@example.com")
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    
    response = client.post(f'/requests/send/{partner.id}', data={
        'requested_skill_name': 'Music Production',
        'offered_skill_name': 'Python Scripting',
        'message': 'Hi! I would love to exchange Python for music production knowledge!'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"sent to Partner User" in response.data or b"Request" in response.data

    with app.app_context():
        req = SkillRequest.query.filter_by(receiver_id=partner.id).first()
        assert req is not None
        assert req.status == 'pending'

def test_cannot_send_request_to_self(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.post(f'/requests/send/{test_user.id}', data={
        'requested_skill_name': 'Something',
        'offered_skill_name': 'Other',
        'message': 'Test'
    }, follow_redirects=True)
    assert b"cannot send" in response.data

def test_sent_requests_page(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.get('/requests/sent')
    assert response.status_code == 200
    assert b"Sent by Me" in response.data

def test_received_requests_page(client, test_user):
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    response = client.get('/requests/received')
    assert response.status_code == 200
    assert b"Received Requests" in response.data


def test_respond_request_with_message(client, test_user, app):
    partner = _create_partner(app, 'resp_partner', 'resp@example.com')
    with app.app_context():
        req = SkillRequest(sender_id=partner.id, receiver_id=test_user.id, offered_skill_name='CSS', requested_skill_name='Python', message='Would love to swap!')
        db.session.add(req)
        db.session.commit()
        req_id = req.id

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    resp = client.post(f'/requests/respond/{req_id}/accept', data={'response_message': 'Happy to connect Saturday!'}, follow_redirects=True)
    assert resp.status_code == 200
    with app.app_context():
        updated = db.session.get(SkillRequest, req_id)
        assert updated.status == 'accepted'
        assert updated.response_message == 'Happy to connect Saturday!'


def test_duplicate_pending_request_blocked(client, test_user, app):
    partner = _create_partner(app, 'dup_partner', 'dup@example.com')
    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    payload = {
        'requested_skill_name': 'Docker',
        'offered_skill_name': 'Flask',
        'message': 'Hi! Would love to learn Docker containers with you.'
    }
    client.post(f'/requests/send/{partner.id}', data=payload, follow_redirects=True)
    resp2 = client.post(f'/requests/send/{partner.id}', data=payload, follow_redirects=True)
    assert b'already have a pending request' in resp2.data
    with app.app_context():
        assert SkillRequest.query.filter_by(sender_id=test_user.id, receiver_id=partner.id).count() == 1


def test_requests_api_summary(client, test_user, app):
    assert client.get('/requests/api/summary', follow_redirects=False).status_code == 302
    partner = _create_partner(app, 'req_api_p', 'req_api_p@example.com')
    with app.app_context():
        db.session.add(SkillRequest(
            sender_id=partner.id, receiver_id=test_user.id,
            offered_skill_name='Guitar', requested_skill_name='Python',
            message='Let us trade Guitar for Python lessons!'
        ))
        db.session.commit()

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.get('/requests/api/summary')
    assert res.status_code == 200
    assert res.get_json() == {'sent_total': 0, 'received_total': 1, 'received_pending': 1, 'accepted_total': 0}


def test_respond_request_reject_flow(client, test_user, app):
    partner = _create_partner(app, 'rej_partner', 'rej_p@example.com')
    with app.app_context():
        req = SkillRequest(sender_id=partner.id, receiver_id=test_user.id, offered_skill_name='SEO', requested_skill_name='Python', message='Would love to swap!')
        db.session.add(req)
        db.session.commit()
        rid = req.id

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.post(f'/requests/respond/{rid}/reject', follow_redirects=True)
    assert res.status_code == 200
    with app.app_context():
        assert db.session.get(SkillRequest, rid).status == 'rejected'


def test_unauthorized_user_cannot_view_request_details(client, test_user, app):
    p1 = _create_partner(app, 'priv_r1', 'priv_r1@example.com')
    p2 = _create_partner(app, 'priv_r2', 'priv_r2@example.com')
    with app.app_context():
        req = SkillRequest(sender_id=p1.id, receiver_id=p2.id, offered_skill_name='Go', requested_skill_name='Rust', message='Private swap proposal!')
        db.session.add(req)
        db.session.commit()
        rid = req.id

    client.post('/auth/login', data={'email': test_user.email, 'password': 'password123'})
    res = client.get(f'/requests/{rid}', follow_redirects=True)
    assert b'do not have access' in res.data
