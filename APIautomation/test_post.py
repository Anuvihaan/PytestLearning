import pytest
import requests


@allure.title("Create booking CRUD")
@allure.description("This test case is to verify the create booking API")
@pytest.mark.crud
def test_post_request():
    #url
    #headers
    #payload
    #method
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

    #Response body verfiication
    #Headers
    #Statuscode
    #JSON Schea validation
    #Time Response
    assert response.status_code == 200
    print(response.headers)
    response_json= response.json()
    booking_id=response_json["bookingid"]
    assert booking_id is not None
    assert booking_id>0
    assert type(booking_id) == int
    firstnae=response_json["booking"]["firstname"]
    checkin=response_json["booking"]["bookingdates"]["checkin"]
    assert firstname=="Sally"
    assert checkin =="2013-02-23"
   

@allure.title("Create booking CRUD")
@allure.description("This test case is to verify the create booking API for negative scenario")
@pytest.mark.crud   
@pytest.mark.negative   
def test_post_request_negative():
    #url
    #headers
    #payload
    #method
    base_url = "https://restful-booker.herokuapp.com"
    base_path = "/booking"
    URL= base_url + base_path
    headers={"Content-Type":"application/json"}
    json_payload = {}
    response = requests.post(url=URL,headers=headers,json=payload)
    print(type(URL))
    print(type(headers))
    print(type(json_payload))

  
    assert response.status_code == 500
  
   