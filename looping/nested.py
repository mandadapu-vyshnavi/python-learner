'''
nested loop: loop inside the loop

first looop: outer loop -->acts like row 
second loop: inner loop --> acts as column 


example :

while i<=3:

    j = 1 
    while j<=2:
        print(i,j)
        j = j + 1
    i = i + 1

for loop :

for outer in range():
    for inner in range():
        #code 

for every row:
    for every student in that row:
        #greet the student 


how nested loop works using for :

for i in range(1,,4):

    for j in range(1,3):
    
        print(i,j)


outer loop runs once 
    inner loop runs completely 
outer loop runs twice 
    inner loop runs completely

why nested loops is used ?
1.Patterns problmes 
2.Matrix operations
3.Tables
4.Games
5.Grid systems
6.Compaaring the elements

Task: square- star patterns

*****
*****
*****
*****

'''

rows = 4

for i in range(rows):
    for j in range(rows):
        print("*",end="")
    print()

'''
example-2: right triangle pattern
*
**
***
****
*****
'''   

for row in range(1, 6):
    for col in range(row):
        print("*", end="")
    print()

'''
example-3: num pattren
1
1 2
1 2 3
1 2 3 4 
1 2 3 4 5

'''

for row in range(1, 6):
    for col in range(1,row+1):
        print(col, end="")
    print()
'''
#example: reverse triangle
* * * * *
* * * * 
* * *
* *
*

'''
for row in range(5,0,-1):
    for col in range(row):
        print("*",end="")
    print()    