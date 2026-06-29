#problem statement:

#take 3 sides from user and check
#whether triangle is 
#1.Isosceles ---> two sides are equal 
#2.equilateral ---> all sides are equal 
#3.scalene ---> 3 different sides 

a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))

#first check if all sides are equal 
if a == b and b == c:
    print("Equilateral triangle")
elif a == b or b == c or a == c:
    print("isosceles triangle")
else:
    print("scalene")