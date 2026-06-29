#take the username 
username = input("enter the username:")

#first comdition 
if username == "admin":
    password = input("enter the password:")

    #nested condition 
    if password == "1234":
        print("login sucessful")
    else:
     print("wrong password")

else:
    print("invalid username")
