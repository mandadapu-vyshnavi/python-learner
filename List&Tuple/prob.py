'''
# problem:23
# Print the elements greater than previous element 
# input:2 5 3 8 6
#       0 1 2 3 4
# conditions:
# 5>2---->yes 
# 3>5---->no
# 8>3---->yes
# 6>8---->no
# output: 5 8 
# '''
# list[2,5,8,3,6]

# arr = list(map(int, input().split()))

# #transverse over the list 
# #iteration stars from 1(second element)

# for i in range(1,len(list)):

#     if arr[i] > arr[i-1]:
#         print(arr[i],end=" ")

'''
# problem:24





# '''
# n = int(input())

# a = list(map(int, input().split()))
# count = 0




'''
problem:25
Find the absolute diff betweeen first and last element in a list 
input:[10,25,-30,-40]
output:10-(-40)
'''
'''
problem:27
move all the negative numbers to the left 
given a list of integers then move all the negative numbers to the 
beggining of the list
note:maintain the order 
example:
input:[1,-2,3,-4,5]
output:[-2,-4,1,,3,5]
'''

'''
problem:28
find the frequency of the element 
Example:
input:[1,2,2,3,3,3]
output:[1,2,3]
'''
a = [1, 2, 2, 3, 3, 3]

for i in set(a):
    print(i, "->", a.count(i))

'''
problem:29
#Rotate list by k positions 
given a list and k integer,rotate 
list to the left by k positions
Example:
input:[11,2,3,4,5]
k = 2
output:[3,4,5,1,2]
'''
a = [1, 2, 3, 4, 5]
k = 2

k = k % len(a)   # handles k > length of list

result = a[k:] + a[:k]
print(result)

''
