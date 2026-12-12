import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("attendee_count", [1, 50, 100])
def test_validate_valid(attendee_count: int) -> None:
    response = client.post("/validate", json={"attendee_count": attendee_count})
    assert response.status_code == 200
    assert response.json() == {
        "rule_id": "R-EVT-001",
        "valid": True,
        "attendee_count": attendee_count,
    }


@pytest.mark.parametrize(
    "attendee_count",
    [0, 101, -5, "2", None, 2.5, 2.0, True, False],
)
def test_validate_invalid(attendee_count: object) -> None:
    response = client.post("/validate", json={"attendee_count": attendee_count})
    assert response.status_code == 422