from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

import app.main as main


def test_health_reports_service_up() -> None:
    response = TestClient(main.app).get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness_reports_database_available(monkeypatch) -> None:
    monkeypatch.setattr(main, "check_database", lambda: True)

    response = TestClient(main.app).get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readiness_reports_database_unavailable(monkeypatch) -> None:
    def fail_check() -> bool:
        raise OperationalError("SELECT 1", {}, RuntimeError("database unavailable"))

    monkeypatch.setattr(main, "check_database", fail_check)

    response = TestClient(main.app).get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}
