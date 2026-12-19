"""Acceptance tests for task filtering."""

import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def test_filter_completed_tasks(client):
    task = client.post("/tasks", json={"title": "completed task"}).get_json()
    client.patch(f"/tasks/{task['id']}/complete")

    response = client.get("/tasks?done=true")

    assert response.status_code == 200
    assert all(item["done"] is True for item in response.get_json())


def test_filter_pending_tasks(client):
    task = client.post("/tasks", json={"title": "pending task"}).get_json()

    response = client.get("/tasks?done=false")

    assert response.status_code == 200
    assert any(item["id"] == task["id"] for item in response.get_json())
    assert all(item["done"] is False for item in response.get_json())


def test_invalid_filter_returns_400(client):
    response = client.get("/tasks?done=invalid")

    assert response.status_code == 400
