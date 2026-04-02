import pytest
import requests
import allure
from conftest import test_create_token,test_create_booking




@allure.feature("Booking Update")
def test_put_request(test_create_token,test_create_booking):
    base_url = "https://restful-booker.herokuapp.com"
    base_path="/booking/"
    param=test_create_booking#remove the function call and use the fixture name as parameter
    put_url=base_url+base_path+str(param)
    cookie="token="+test_create_token#remove the function call and use the fixture name as parameter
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



#we can create as any testcases as we want
def test_put_request1():
    pass


def test_put_request2():
    pass