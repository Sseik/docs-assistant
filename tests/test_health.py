from fastapi.testclient import TestClient


def test_health(client: TestClient) -> None:
    res = client.get("/health")
    json = res.json()
    assert res.status_code == 200
    assert json["status"] == "ok"
    assert json["environment"] == "test"
