from fastapi.testclient import TestClient

from agenda.api import app

client = TestClient(app)


def test_health():
    response = client.get('/healthz')
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}


def test_empty_agenda_contract():
    response = client.get('/api/v1/agenda')
    assert response.status_code == 200
    assert response.json() == {'items': []}
