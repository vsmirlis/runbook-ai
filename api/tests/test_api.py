from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["mode"] == "safe-demo"


def test_answer_has_citation_and_action():
    response = client.post(
        "/api/ask", json={"question": "Disk usage is above 90 percent. What should I inspect?"}
    )
    assert response.status_code == 200
    body = response.json()
    assert body["citations"][0]["runbook_id"] == "rb-disk-01"
    assert body["action"]["requires_approval"] is True


def test_action_requires_reason():
    answer = client.post("/api/ask", json={"question": "Please inspect disk usage safely"}).json()
    response = client.post(
        f"/api/actions/{answer['action']['id']}/approve", json={"actor": "operator", "reason": "no"}
    )
    assert response.status_code == 422


def test_action_executes_once():
    answer = client.post("/api/ask", json={"question": "Please inspect queue worker health"}).json()
    action_id = answer["action"]["id"]
    payload = {"actor": "operator", "reason": "Incident triage approved"}
    assert client.post(f"/api/actions/{action_id}/approve", json=payload).status_code == 200
    assert client.post(f"/api/actions/{action_id}/approve", json=payload).status_code == 409
