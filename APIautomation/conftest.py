import pytest
import requests
import allure


#conftest can be used to create fixtures which can be used across the test cases
@pytest.fixture
def test_create_token():
    base_url = "https://restful-booker.herokuapp.com"
    base_path = "/auth"
    URL= base_url + base_path
    headers={"Content-Type":"application/json"}
    payload = {
    "username": "admin",
    "password": "password123"
 }
    response = requests.post(url=URL,headers=headers,json=payload)
    data=response.json()
    token=data["token"]
    print(token)
    return token

@pytest.fixture
def test_create_booking():
     base_url = "https://restful-booker.herokuapp.com"
     base_path = "/booking"
     URL= base_url + base_path
     headers={"Content-Type":"application/json"}
     payload = {
    "firstname": "Sally",
    "lastname": "Brown",
    "totalprice": 111,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2013-02-23",
        "checkout": "2014-10-23"
    },
    "additionalneeds": "Breakfast"
 }
     response = requests.post(url=URL,headers=headers,json=payload)
     assert response.status_code == 200
     response_json = response.json()
     return response_json["bookingid"]

     base_url= "https://restful-booker.herokuapp.com"
     base_path ="/booking"
     params=test_create_booking()
     put= base_url + base_path+str(params)
     cookie="token="+test_create_token()
     headers={
          "Content-Type":"application/json",
          "cookie":cookie
          }
     print(headers)
     json_payload = {
        "firstname": "Sally",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
        "checkin": "2013-02-23",
        "checkout": "2014-10-23"
        },
            "additionalneeds": "Breakfast"
        }

     response=requests.put(url=put,headers=headers,json=json_payload)
     assert response.status_code == 200   
     data=response.json()
     assert data["firstname"]=="Anu","failed message-Incorrect firstname"



@allure.feature("Booking Update")
def test_put_request():
    base_url = "https://restful-booker.herokuapp.com"
    base_path="/booking/"
    param=test_create_booking()
    put_url=base_url+base_path+str(param)
    cookie="token="+test_create_token()
    headers = {
        "Content-Type": "application/json",
        "Cookie": cookie
    }
    print(headers)
    json_payload = {
        "firstname": "Anu",   # changed name to test update
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2013-02-23",
            "checkout": "2014-10-23"
        },
        "additionalneeds": "Breakfast"
    }

    response = requests.put(url=put_url, headers=headers, json=json_payload)
    print(type(put_url))
    print(type(headers))
    print(type(json_payload))

    assert response.status_code == 200
    data = response.json()
    booking_id=data["bookingid"]
    return booking_id
   

@pytest.fixture   
def read_csv_file():
    pass
