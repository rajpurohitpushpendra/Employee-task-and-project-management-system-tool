from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_task_crud():
    response = client.post("/tasks/", json={
        "title": "Test Task",
        "description": "Testing task",
        "assigned_employee": "Employee 1",
        "status": "Pending"
    })
    assert response.status_code == 200
    task_id = response.json()["task"]["id"]

    assert client.get(f"/tasks/{task_id}").status_code == 200
    assert client.get("/tasks/").status_code == 200

    response = client.patch(f"/tasks/{task_id}", json={
        "status": "Completed"
    })
    assert response.status_code == 200

    assert client.delete(f"/tasks/{task_id}").status_code == 200

def test_project_crud():
    response = client.post("/projects/", json={
        "name": "Test Project",
        "description": "Testing project",
        "status": "Active"
    })
    assert response.status_code == 200
    project_id = response.json()["project"]["id"]

    assert client.get(f"/projects/{project_id}").status_code == 200
    assert client.get("/projects/").status_code == 200

    response = client.patch(f"/projects/{project_id}", json={
        "status": "Completed"
    })
    assert response.status_code == 200

    assert client.delete(f"/projects/{project_id}").status_code == 200

def test_missing_task():
    assert client.get("/tasks/999999").status_code == 404

def test_missing_project():
    assert client.get("/projects/999999").status_code == 404
