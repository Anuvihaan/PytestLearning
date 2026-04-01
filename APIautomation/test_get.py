import requests

def test_get_request():
    response = requests.get("https://restful-booker.herokuapp.com/booking")
    response_status=response.status_code
    assert response_status == 200
