def test_public_homepage_and_about(client):
    r_home = client.get('/')
    assert r_home.status_code == 200
    assert b'SkillSwap' in r_home.data

    r_about = client.get('/about')
    assert r_about.status_code == 200
    assert b'Philosophy' in r_about.data


def test_404_page(client):
    resp = client.get('/nonexistent-skillswap-page-xyz')
    assert resp.status_code == 404
    assert b'Page Not Found' in resp.data
