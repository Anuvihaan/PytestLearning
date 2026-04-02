#env  file( dot.env)
#how do you store your password,username or credentials in your code


# def login_test():#bad practicie to use these and for this create seperate env file and install dot env 
#     username="admin"
#     password="password123"
#     assert username=="admin"
#     assert password=="password123"

from dotenv import load_dotenv
import os

def test_login():
    load_dotenv()
    username=os.getenv("USERNAME")
    password=os.getenv("PASSWORD")
    print(username,password)

    #advantages of using this env file it can be nevr be pushed to gitrepo
    #we need to add .gitignore file and in jenkins we can basically create env file at run time
    #to secure ur credentials so we use env file
    