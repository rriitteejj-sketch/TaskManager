import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200

def test_add_task(client):
    response = client.post("/add", data={"title": "Faire le projet DevOps"})
    assert response.status_code == 302

def test_complete_task(client):
    client.post("/add", data={"title": "Test Task"})
    response = client.get("/complete/1")
    assert response.status_code == 302

def test_delete_task(client):
    client.post("/add", data={"title": "Task to delete"})
    response = client.get("/delete/1")
    assert response.status_code == 302
