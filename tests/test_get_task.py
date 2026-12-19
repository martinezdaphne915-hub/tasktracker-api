def test_get_existing_task(client):
    created = client.post("/tasks", json={"title": "Study TP3"})
    task_id = created.get_json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.get_json()["id"] == task_id
    assert response.get_json()["title"] == "Study TP3"


def test_get_unknown_task_returns_404(client):
    response = client.get("/tasks/999999")

    assert response.status_code == 404
