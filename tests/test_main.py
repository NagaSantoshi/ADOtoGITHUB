from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_read_item():
    response = client.post("/items/1", json={"name": "Book", "description": "A good book", "price": 10.5})
    assert response.status_code == 200
    data = response.json()
    assert data["item_id"] == 1

    response = client.get("/items/1")
    assert response.status_code == 200
    data = response.json()
    assert data["item"]["name"] == "Book"

def test_update_item():
    client.post("/items/2", json={"name": "Pen", "description": "Blue pen", "price": 1.5})
    response = client.put("/items/2", json={"name": "Pen", "description": "Red pen", "price": 2.0})
    assert response.status_code == 200
    data = response.json()
    assert data["item"]["description"] == "Red pen"

def test_delete_item():
    client.post("/items/3", json={"name": "Notebook", "description": "Spiral", "price": 5.0})
    response = client.delete("/items/3")
    assert response.status_code == 200
    data = response.json()
    assert data["detail"] == "Item deleted"
