from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_all_services():
    response = client.get("/user/get_all_services")
    assert response.status_code == 200
    assert response.json is not None

def test_get_all_masters():
    response = client.get("/user/get_all_services")
    assert response.status_code == 200
    assert response.json is not None

def test_master_services():
    master_id = 1
    response = client.get(f"/user/master_services/{master_id}")
    assert response.status_code == 200

def test_book_in_the_past_tense():
    data = {
        "id_master": 1,
        "id_service": 1,
        "date_time": "2026-06-10T13:15:55.092Z",
        "name": "string",
        "surname": "string",
        "email": "user@example.com",
        "number": "75664351643"
}
    
    response = client.post("/user/book/", json=data)
    assert response.status_code == 400
    
def test_book():
    data = {
        "id_master": 1,
        "id_service": 1,
        "date_time": "2026-06-29T13:15:55.092Z",
        "name": "test_user",
        "surname": "test_user",
        "email": "test@example.com",
        "number": "75664351643"
}
    
    response = client.post("/user/book/", json=data)
    assert response.status_code == 200
    
def test_auth():
    data={
        "firstname": "test",
        "surname": "test",
        "password": "test1234"
    }
    response = client.post('/auth/login', json=data)
    assert response.status_code == 200
    token = response.json 
    print(token)