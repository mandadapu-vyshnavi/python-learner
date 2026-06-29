'''
sms ---> click on this link 
to get 100 rs 

if sms has "click on link":
   print("spam")

win money 20000 by playing games 

100 percent placements get the opportunity


 message input():

if "win money" in message 
    print("spam message")
 
    

'''

#taking the message from the user 
message = input("enter the message: ")

#converstion of message to lower 
message = message.lower()

#spam --detection 

if "win money" in message:
    print("spam message detected")
elif "free offer" in message:
    print("spam message detected")
elif "click this" in message:
    print("spam message detected")
else:
    print("nom spam")


'''

a = 10  
b = 10 
a is b     ---?True/false


is ---> will checks the identity(memory location)

a in b ? -->

in ---> checks for thr value 

a = [1,2,3]
b = [1,2,3]
c = a

a is b ? ---false 
a in b ? ---?false
a is c ---> True

1 in b ? True 

identity : is,is not 

'''