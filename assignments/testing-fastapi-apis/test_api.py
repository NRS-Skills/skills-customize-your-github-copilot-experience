# Pytest starter tests for the FastAPI task API

import pytest
from fastapi.testclient import TestClient

import app as task_api


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    monkeypatch.setattr(task_api, "tasks", {})
    return TestClient(task_api.app)


def test_list_tasks_starts_empty(client: TestClient) -> None:
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []


# TODO: Add tests for creating a task and checking its response.
# TODO: Add tests for listing tasks and retrieving a task by ID.
# TODO: Add tests for updating a task.
# TODO: Add tests that unknown task IDs return a 404 response.
