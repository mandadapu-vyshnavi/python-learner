'''
problem statement:

simulate the ATM system:
1.correct pin is required 
2.withdraw only ifb sufficient balance is available intial balance = 5000
                                            pin check 
                                                |
                                            Balance check
                                                |
                                            withdraw the amount



'''            


balance = 5000
pin = int(input("enter the pin"))
#checking the pin 
if pin == 6922:
    amount = int(input)
#check the amount availability 
   if amount <= balance:
# deduct the amount from balance
     balance = balance - amount 
#display the updated amount 
print("withdrawl is successful")
print("remaining balance :,"balance)
else:
   print("less amount")
else:
   print("invalid pin")