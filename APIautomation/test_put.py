import pytest
import requests
import allure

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
    assert response.status_code == 200
    response_json = response.json()
    return response_json["token"]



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
    assert response.status_code == 200
    data = response.json()
    assert data["firstname"] == "Anu", "failed message - Incorrect firstname"


def test_delete_request():
    try:
        url="https://restful-booker.herokuapp.com/booking/1"
        booking_id=test_create_booking()
        delete_url=url+str(booking_id)
        cookie_value="token="+test_create_token()
        headers={
            "Content-Type":"application/json",
            "Cookie":cookie_value
        }
        print(headers)
        response=requests.delete(url=delete_url,headers=headers)
        assert response.status_code == 201
    except Exception as e:
         print(e)