def check_login (username, password):
    correct_username = "DangerUsername"
    correct_password = "DangerPassword"

    if username == correct_username and password == correct_password:
        return True
    else:
        return False

username = input("Enter Your Username: ")
password = input("Enter Your Password: ") 

result = check_login(username, password)

if result == True:
    print("Login Successful")
else:
    print("Invalid Username or Password")