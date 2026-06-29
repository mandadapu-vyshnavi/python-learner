












'''
# Example:
# sum of any two digits should be equal to target,print(pair)
# target = 15
# arr = [1,2,3,5,7,10,11,15]
#        L                R     #L=increment,R=decrement
#        0 1 2 3 4 5 6 7 8
# 1+2 ----> 3
# 1+3 ----> 4
# 1+5 ----> 6
# 1+7 ----> 
# 1+10
# 1+11

# '''
# target = 15
# n = len(arr)
# arr = [1, 2, 3, 5, 7, 10, 11, 15]

# for i in range(n):
#     for j in  range(i+1,n):
#         current_sum = arr[i]+arr[j]

#         if current_sum == target:
#             print("pair found:",arr[i],arr[j])

'''
arr = [1, 2, 3, 5, 7, 10, 11, 15]
       0  1  2  3  4  5    6  7
       L        L     R        R
                          = 1+15 = 16 > target 
                               R--
                               14 < target 
                               L++
                            1+11 = 12 < target
                            2+11 = 13 < target 
                            3+11 = 14 < target 
                            5+11 = 16 > target 
                               R --
                            


'''
##### two pointer approach
arr = [1, 2, 3, 5, 7, 10, 11, 15]

target = 15

left = 0 
right = len(arr)-1 

while left < right:
    current_sum = arr[left]+arr[right]

#if the target is found 

if current_sum == target:
    print("pair is found:",arr[left],arr[right])

'''
problem 33
check an array is palindrom using two pointers
'''
arr = [1, 2, 3, 2, 1]

i = 0
j = len(arr) - 1

while i < j:
    if arr[i] != arr[j]:
        print("Not Palindrome")
        break
    i += 1
    j -= 1
else:
    print("Palindrome")

'''
problem 34
move zeroes to the end of the list 
input:[1,0,4,-2,0]
output[1,4,-2,0,0]
'''
arr = [1, 0, 4, -2, 0]

result = [x for x in arr if x != 0] + [0] * arr.count(0)

print(result)
'''
problem:35
sort the binary array :
Example:
input:[1,0,0,1,1,0,1]
output:[0,0,0,1,1,1,1]
'''
arr = [1, 0, 0, 1, 1, 0, 1]

arr.sort()

print(arr)
