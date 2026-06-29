#largest of 4 numbers 
#1.logical  operators and conditionals 

a = int(input("enter first number: "))
b = int(input("enter second number: "))
c = int(input("enter third number: "))
d = int(input("enter fourth number: "))

if a >= b and a >= c and a >= d:
    print("a is larger")

elif b >= a and b >= b and b >= c:
    print("b is larger")
elif c >= a and c >= b and c >= c:
    print("c is larger")
else:
    print("d is larger")


#task: write the pseudocode for above   
 '''

 START

 input a,b,c,d

 IF a is grestest 
    dispaly a
ELSE IF b is greatest 
    Diplay b
ELSE IF c is greatest
    Display c 
ELSE 
    Display d 

END 

'''

#truthly or falsy statements
if 0:
    print("hello")
# it will execute 

#short circuit evaluation 

if True or 10/0:
    print("safe")
#No -error and prints safe 

if True:
    print("hello")
    
                


 