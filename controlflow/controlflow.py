# Decision  makimg ability
# control flow decides
# 1.how many times to execute what to execute 
# human analogy
''''
 
 
 
 
 '''

# program also needs decision making ability
# control flow: determines
#which statement to execute and in what order
'''
3-Types of control flow
1.sequential : Top to bottom execution
2. conditional: decision makiing
3. looping: Repetiion

'''
# if --> 
#& executes if condition 

#Synatx:
#if condition:
# statements 
#Example:
age = 21
if age>20:
    print("eligible")
print ("not eligible")
'''
Execution flow
     condition true?
           |
           execute the block 

'''
x = 10
if x>5:
    print("hello")

# if-else : what if statement becomes false 
# if condition :
#      statement
# else:
#     statements
# Example:                    Even/odd

# take input
num = int(input("Enter the number"))

# check the condition 
if num %  2 == 0:
    print("Even number")
else:
    print("Odd numbers")

    '''

    execution flow
                                               condition  ?
                                           /                \
                                         true               false
                                           |                  |
                                           even              odd
    
    '''

# elif ladder
#Multiple conditions: multiple  decisions

# if condition:
#     statement-1
# elif condition-2:
#     statements
# else:
#     statement
  # Task : build a student grading system
# marks = int(input("Enter the value"))
# if marks >= 50:
#     print("pass")
# else:
#     print("fail")
# attendance = 90
# marks = 80
# income = 150000
# if attendance >= 85 and marks >= 75:
#     if income < 200000:
#         print("Eligible for Full scholarship")
#     else:
#         print("Elgible for Partial scholarhip")
# else:
#     print("Not Elgible")
 
marks = 90
if marks >=50:
    print("c")
elif marks >=90:
    print("A")
else:
    print("Fail")