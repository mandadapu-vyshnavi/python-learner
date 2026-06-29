'''
            logic for password verification 

                   store the original password
                           |
                    ask  the user for input
                           |
            compare the entered password with original pass
                           |
                    if wrong:
                        show error message 
                        ask again
                             |
                    if correct:
                        stop loop 
                        login sucessful


'''

password = "vyshu@appu"

entered = input("Enter password: ")

while entered != password:
    print("Wrong password")
    entered = input("Enter password again: ")

print("Login successful")
