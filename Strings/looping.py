'''
what is a loop?
    A loop is a used to repeat the block of code
    Instead of writing the logics again and again 
    we will repeat the code
    print("Hello")
    print("Hello")
    print("Hello")
    print("Hello")



'''
# looping ---2 types
#   /          \
#  for         while

'''
for --> used when number of iterations are known
while--> num of iterations 

benefits:
1. Reduces the code duplication  & complexities
2.save time
3. make our programs very efficient
4. helps in the automaion


                  Execution flow of loops 
                           
                         start
                          |
                       condition  check
                          | 
                         True  --> Execute the block
                          |
                       Repeat
                          |
                         False -->stop

'''
# for loop:   it iterates on the sequences
# list ,tuple,range,strings
 # these are performed on the sequence
'''
c - programming
for (i = 0 ,i <n,i++)
i = 0 --> initialization
i<n --> condition
i++ --> increment

}
python :
list --> collection of order 
list --> [,,,,,]
list is multable


'''
frnds =["sree","sri","mouni"]
# syntax :
# for var in sequences:
# statements 
for frnd in frnds:
    print (frnd)

    # 2nd way ?
    # range (start ,end-1,step)
    #range(1,11)
    for i in range(5):
        print(i)

    for i in range (1,16):
        print(i)
    

    # Task :Multilplication table -5
    
    for i in range (1,11): 
        a = 5*1
        print(a)



# sum of numbers(1,6) 1+2+3+4+5 -->15
result = sum(range(1,6))
print(result)
num = 5
for i in range(1,11):
    print(num, "x",i, "=" ,num*i) 

total=0
for i in range(1,11):
    total  +=i
print(total)



#Task: s = "hari" now count char in your name uing 

word = "hari"
char_count = {}

for i in word:
    if i in char_count:
        char_count[i] +=1
    else:
        char_count[i] = 1
        print(char_count)
    
    # use for loop and print only
    # even numbers upto 20

    # dont write even number logic 


    for i in range(2,21,2):
        print(i)

    # Reverse of the sequence
    # 1, 11---> 
    for i in range(11,1,-1):
        print(i)


# while ----> 
# syntax :
# while condition:
# statements
# example :
i = 1

while i<=5:
    print(i)
    i +=1
    while True:
        print("run forever")

#sum of numbers -- using while
'''
num = input()
total = 0
while num !=0:
    total +=num
    num = input()
 '''