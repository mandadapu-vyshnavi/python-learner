'''
problem:subarray

find the first continuous subarray whose sum equal to the target 

arr = [1,4,20,3,10,15]

 target =   33

 output:[20,3,10]

 
 Arr = [1,4,20,3,10,5]
        i    j
sub = [1,4,3] = 8


brute force 

index = 0 


not found 

index = 1 


not found 

index = 2 

target found at 20,3,10 = 33

'''
'''
##### brute force approach ::::::::::::
arr = [1,4,20,3,10,5] 
     #  0 1 2  3  4 5 
target = 33
#take flate array 
found = false 
                    # 6         i = 2 
for i in range(len(arr)): # in looping starts with 0 1 2  3 4 5
     current_sum = 0 
                2,6 
    for j in range(i,len(arr)): #2 3 4 5
                 j = 4
        current_sum = curent_sum + arr[j]
                    = 20+3+10
# check the target 
if current_sum== target:
    print(arr)[i:j+1]
          2:5        
    found = true 

    break
'''

'''
# sliding window approach for above problem :::::::
 in this method we will increace and drecese 

       0 1  2  3  4 5
arr = [1,4,20,3,10,5]   R= Expand the window 
       L                L = shrink(subraction) it is done until the target is found
       R              R increased untill sum is greater 
                      if sum is greater the shrink the L
target = 33
R = 0 
window    sum 
[1] =      1      sum <target 
[1,4] =    5      sum<target 
[1,4,20]=  25     sum<target 
[1,4,20,3]= 28    sum<target 
[1,4,20,3,10]=38   sum>target 
 now we have to remove 1 

 [4,20,3,10]=37  sum>target 
 [20,3,10]=33  sum==target 
'''
'''
arr = [1,4,20,3,10,5]
target = 33

left = 0
curr_sum = 0

for right in range(len(arr)):
    curr_sum += arr[right]

    while curr_sum > target:
        curr_sum -= arr[left]
        left += 1

    if curr_sum == target:
        print("Found")
        print(arr[left:right+1])
        break
'''
'''
problem:3  most repeated prob
find the length longest continous subarray 
problem statement: that contains no repeating elements 
Example:
input:[1,2,3,1,2,3,4]
output:4
i=0
[1] = unique
[1,2]= unique
[1,2,3]= unique
[1,2,3,4]=dupilicate
length = 3

i=1
[2]= unique
[2,3]= unique
[2,3,1]= unique
[2,3,1,2]= duplicate
length = 3

i=2
[3]=unique
[3,1]=unique
[3,1,2]=unique
[3,1,2,3]=duplicate
length = 3

i=3
[1]=unique
[1,2]=unique
[1,2,3]=unique
[1,2,3,4]=unique
length = 4

best answer
length = 4
'''
#by using brute force approch 

arr = [1,2,3,1,2,3,4]

left = 0
seen = set()
max_len = 0

for right in range(len(arr)):

    while arr[right] in seen:
        seen.remove(arr[left])
        left += 1

    seen.add(arr[right])

    max_len = max(max_len, right - left + 1)

print(max_len)

#using sliding window 

arr = [1,2,3,1,2,3,4]

left = 0
seen = set()
max_len = 0

for right in range(len(arr)):

    while arr[right] in seen:
        seen.remove(arr[left])
        left += 1

    seen.add(arr[right])

    window_len = right - left + 1
    max_len = max(max_len, window_len)

print(max_len)
'''
find the longest substring without repeating any character 
Example:
input:"abcabcbb"
output:3  --->abc
'''

s = "abcabcbb"

left = 0
seen = set()
max_len = 0

for right in range(len(s)):

    while s[right] in seen:
        seen.remove(s[left])
        left += 1

    seen.add(s[right])

    max_len = max(max_len, right - left + 1)

print(max_len)