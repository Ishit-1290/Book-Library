from fastapi.testclient import TestClient
from app.main import app
from app.db.database import Base, engine
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_register_login_and_book_crud():
    # register
    r = client.post("/api/v1/auth/register", json={"name": "alice", "email": "alice@example.com", "password": "secret"})
    assert r.status_code == 201
    user = r.json()
    assert user["email"] == "alice@example.com"

    # login
    r = client.post("/api/v1/auth/token", data={"username": "alice@example.com", "password": "secret"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # create book
    r = client.post("/api/v1/books", json={"title": "Catcher", "author": "Salinger", "description": "Classic"}, headers=headers)
    assert r.status_code == 201
    book = r.json()
    book_id = book["id"]

    # get book
    r = client.get(f"/api/v1/books/{book_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "Catcher"

    # update book
    r = client.put(f"/api/v1/books/{book_id}", json={"title": "Catcher Updated"}, headers=headers)
    assert r.status_code == 200
    assert r.json()["title"] == "Catcher Updated"

    # delete
    r = client.delete(f"/api/v1/books/{book_id}", headers=headers)
    assert r.status_code == 204

    # verify gone
    r = client.get(f"/api/v1/books/{book_id}")
    assert r.status_code == 404
