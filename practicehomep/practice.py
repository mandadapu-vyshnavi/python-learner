'''
DAY-01
1> Even or Odd ::::::
'''
n = int(input("Enter the number"))
if n%2==0:
   print("number is even ")
else:
   print("number is odd")

'''
2> negetive,positive,zero :::::::
'''
n = int(input("Enter the number"))
if n>0:
   print("enter positive")
elif n<0:
   print("enter negitive")
else:
   print("enter zero")

'''
3> divisible by 5 :::::
'''
n = int(input("Enter the number"))
if n%5==0:            #==0 checks if the remainder is equal to 0 or checks value 
   print("divisible by 5")
else:
   print("not divisible by 5")