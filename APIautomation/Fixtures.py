#fixture(concept in python)#pytest
#you can use fixtures  1.setup,teardown resources in your testcases
#pass soe of the data to other testcases
#for ex test_put_request()-->needs bookingid and token which is created in test_post_request() 
# so we can use fixtures to pass the data from one test case to another test case
#test_delete_request()-->needs bookingid and token which is created in test_post_request()
#we can use fixtures to pass the data from one test case to another test case
#test_patch_request()-->needs bookingid and token which is created in test_post_request()

import pytest

@pytest.fixture
def sample_data():
    data=[1,2,3,4,5] #type -->list
    return data

def sample_data2():
    return True


#want to inject this data to this later we can use fixtures
def test_number1_sample_data_to_injected():
    data2=sample_data()
    assert len(data2)==5


#here are using using fixtures to inject the data to this test case
def test_number2_sample_data_to_injected(sample_data):
    assert len(sample_data)==5

#fixtures we can use it another testcases
def test_2(sample_data,sample_data2):
    assert 3 in sample_data
    assert sample_data2 == True