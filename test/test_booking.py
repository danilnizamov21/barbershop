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
    

    
def test_auth():
    data={
        "firstname": "test",
        "surname": "test",
        "password": "test1234"
    }
    response = client.post('/auth/login', json=data)
    assert response.status_code == 200
    
def test_master_create_schedule():
    data = {
        "weekday": "понедельник",
        "start_time": "08:00",
        "end_time": "22:00",
        "start_of_lunch": "12:00",
        "end_of_lunch": "13:00"
    }
    response = client.post("/master/create_schedule", json=data)
    assert response.status_code == 200

def test_master_update_schedule():
    data = {
    "start_time": "09:00",
    "end_time": "20:00",
    "start_of_lunch": "12:15",
    "end_of_lunch": "13:00"
}
    response = client.put("/master/update_schedule?weekday=понедельник",json=data)
    assert response.status_code == 200

def test_get_schedule():
    response = client.get("/master/get_schedule")
    assert response.status_code == 200

def test_add_master_service():
    data = {
        "id_service": 1,
        "added_value": 250,
        "time": 45
        }
    response = client.post("/master/add_service", json=data)
    assert response.status_code == 200
    
def test_delete_schedule():
    response = client.delete("/master/delete_schedule?weekday=понедельник")
    assert response.status_code == 200