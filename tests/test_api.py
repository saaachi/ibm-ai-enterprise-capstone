from app import app

def test_api_response():
    client = app.test_client()
    response = client.get("/predict")
    assert response.status_code == 200
