import pytest
from fastapi.testclient import TestClient

from backend import config, storage
from backend.main import app
from backend.supabase_store import StorageError

client = TestClient(app)


class RecordingStore:
    def __init__(self, error: Exception | None = None):
        self.owners: list[str] = []
        self._error = error

    def list_summaries(self, owner_id: str) -> list:
        self.owners.append(owner_id)
        if self._error:
            raise self._error
        return []


@pytest.fixture(autouse=True)
def public_access(monkeypatch):
    monkeypatch.setattr(config, "APP_PASSWORD", "")
    monkeypatch.setattr(config, "IS_VERCEL", False)


def test_keepalive_queries_the_store_without_a_visitor_id(monkeypatch):
    store = RecordingStore()
    monkeypatch.setattr(storage, "get_store", lambda: store)

    response = client.get("/api/keepalive")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert len(store.owners) == 1


def test_keepalive_reports_503_when_the_store_fails(monkeypatch):
    store = RecordingStore(error=StorageError("Supabase GET /rest/v1/conversations returned 500"))
    monkeypatch.setattr(storage, "get_store", lambda: store)

    response = client.get("/api/keepalive")

    assert response.status_code == 503
    assert "500" not in response.text
