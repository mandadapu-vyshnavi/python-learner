'''
problem-08
Find the largest odd number:
Example:
input : [1,2,4,6,9]
output : 9

Logic Flow: 
             Traverse list
                |n
            check for thr odd condition 
                |
            track the max value   
'''

a = [1,2,4,5,9]

largest_odd = -1

for i in a:

    if i%2 != 0: 
        if i > largest_odd:
            largest_odd = i 

print(largest_odd)

'''
problem-09:
Create a list of squares:

input : [1,2,3,4]
output : [1,4,9.16] (New list)

# Logic flow :
                 create a empty list 
                         |
                traverse original list 
                         |
                append the squares of each number 

'''
a = [1,2,3,4]

squared_list = []

for i in a:
    squared_list.append(i*i)

print(squared_list)

'''
problem-10:
Check whether the given exists in a list 

b = [10,20,30,40]

key = 30 

output: Element found 
'''
b = [10, 20, 30, 40]
key = 30

if key in b:
    print("Element found")
else:
    print("Element not found")

'''
problem:11
find the common elements in both the lists 

a = [1,2,3,4,5]
b = [3,4,5,6,7]

common elements : 3,4,5
'''
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

for item in a:
    if item in b:
        print(item)

'''
problem:12
swap the first and last element in a list 

input : [1,2,3,4,5]
output : [5,2,3,4,1]

'''
a = [1, 2, 3, 4, 5]

a[0], a[-1] = a[-1], a[0]

print(a)

#Tuples:
'''
problem 12:
find the maximum in a tuples 
t = (10,20,30,40)

output: 40 
'''
t = (10, 20, 30, 40)

print(max(t))

'''
problem-13:
convert tuple into the list 

t = (1,2,3)
a = list(t)

print(a)

'''
t = (1, 2, 3)

a = list(t)

print(a)

'''
# problem-14:
# Find the avg of  the numbers in a list 
# Note: Take the input from the user in a list
# '''
# n = int(input())
# a = list(map(int, input().split()))

# total = 0

# for i in a:
#     total += i

# avg = total/n

# print(avg)

# '''
# problem-15
# Find all the odd numbers in a list 
# Note: take the list as input from user 
# '''

# a = list(map(int, input().split()))

# for i in a:
#     if i % 2 != 0:
#         print(i, end=" ")

'''
problem:16
Find the sum of the digits of each digit element in a list 
Example : 
input:[10,20,30,44]
output:[1,2,3,8]

'''
a = [10, 20, 30, 44]

result = []

for num in a:
    s = 0
    while num > 0:
        s += num % 10
        num //= 10
    result.append(s)

print(result)

'''
# problem-17
# Find the sum of the digits of each digit element in a list 
# general: 123--->1+2+3:6

# '''


# n = int(input())

# s = 0

# while n > 0:
#     s += n % 10
#     n //= 10

# print(s)

'''
#problem:17

find the number of elements greater then avg
input:[1,2,3,4,5]
avg=3
output:2
'''
'''
n = int(input())
a = list(map(int, input().split()))

avg = sum(a) / len(a)

count = 0

for i in a:
    if i > avg:
        count += 1

print(count)
'''
'''
problem-19
Find the difference between largest and smallest number in a list 
'''
'''
n = int(input())
a = list(map(int, input().split()))

largest = max(a)
smallest = min(a)

print(largest - smallest)
'''
'''
problem-20
count the numbers ending with 5
Example :
input : [25,33,44,65]
output : 2
'''
lst = [25, 33, 44, 65]

count = 0
for i in lst:
    if i % 10 == 5:
        count += 1

print(count)

'''
problem-21
replace the negitive numbers with zeros

Example:
input:[1,-2,8,5,-7]
output:[1,0,8,5,0]
'''
lst = [1, -2, 8, 5, -7]

for i in range(len(lst)):
    if lst[i] < 0:
        lst[i] = 0

print(lst)

'''
problem-22
product of all the elements in a list
'''
lst = [1, 2, 3, 4, 5]

product = 1
for i in lst:
    product *= i

print(product)



