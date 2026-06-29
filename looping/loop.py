''''

what is a loop?
A loop is used to repeat the block of code 
instead of writting the logics again and again 
we will repeat the code 



print("hello")
print("hello")
print("hello")
print("hello")

'''

# # looping ---2 types 
#      /        \
#     for       while 
'''

for --->  used when num of iterations are known
while ---> num of itertions are 

benefits:
1.Reduces the code duplication & complexities 
2.save time 
3.make our programs very efficient
4.helps in the 


                      exection flow loops 

                            start 
                              |
                            condition check 
                               |
                            true --->execute the block 
                               |
                               repeat 
                               |
                               False ---> stop 
'''

#for loop: it iterates on the sequences 
#either list,tuples,range,strings
'''
c- programming 

for(i = 0; i<n; i++)
    i = 0 intialization 
    i<n ---> condition 
    i++ --> increment
}

python :
list --> collection of ordered elements 
List --> [,,,]

'''

frnds = ["harsha","appu","lahari"]

#syntax:

# for var in sequence:
#     statements

for frnd in frnds:
    print(frnd)

#2nd way?

#range(start,end-1,step)
#range(1,11)
#we use range to get in the sequence 

for i in range (5):
    print(i)

for i in range (1,16):
    print(i)

#task: print the multiplication table forloop - 5

num = 5

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

#task: sum of numbers (1,6) 1+2+3+4+5 --> 15

total = 0

for i in range(1,6):
    total +=i

print(total)

#task: s = "vyshu" now count char in your name using forloop

s = "vyshu"
count = 0

for ch in s:
    count = count + 1

print("Number of characters =", count)

#use for loop and print only 
#even numbers upto 20
#dont write even num logic

for i in range(2, 21, 2):
    print(i)

#Reverse of the sequence 
#1 , 11--> 11,1

for i in range(11,1):
    print(i)

#while ---->
#syntex 
#while condition:
#   statements 

#example:

i = 1 #when i =6 exits the loop

while i<=5:
    print(i)
    i +=1 

#infinite loop 
while True:
    print("run forever")

#sum of numbers --using while 
#do sum untill the input is 0

'''

num = int(input()) 5
total = 0

while num != 0:
   total +=num #total = total + num
                 0    =   0   +  5 ---> 5 
                 5    =   5   +   10 ---> 15 
                 15   =   15  +   6   ---> 21
   num = int(input())
   
print(total)


'''
'''
example - 2

#print the even numbers from 2-20?

                            # exection flow(logic)

                               # starts from 2 
                                   # |
                                  #checks if number is <= 20 
                                    |
                                    print(num)
                                    |
                                increment the number by 2 
                                    |
                                 repeat
                                    |
                                 stop after 20
'''                               

num = 2

while num <= 20:
    print(num)
    num += 2