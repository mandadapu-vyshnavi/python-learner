'''
kadane's algorithm: max sub arrays problem 

arr = [2,-1,3,-2,4]

find the contigious sub array with max sum 
sub array : [-1,3,-2] right 
            [2,3] invalid 

subarrays        sum 
[2]               2
[2,-1]            1 
[2,-1,3,3]        4 
[2,-1,3,-2]       2
[2,-1,3,-2,4]     6

i = 1
[-1]           1
[-1,3]         2
[-1,3,-2]      0
'''
'''
kadame's algorith main idea

At every element we decide:
two choices :
1.continue previous subarray 
          (or)
2.start a new subarray 

current_sum = -5
next_element = 10 

-5+10 = 5  #discarding the previous (-ve)
next == 10 

arr = [2,-1,3,-2,4]
 
current_sum = 2
max_sum = 2

index:1
      -1
      choice-1: extend the array 
      2+(-1)= 1
      choice-2: start a new array
      -1
index 2: 3
     choice-1:extend the array 
     2+(-1)


index 3:
choice -1: extend the array 
     2+(-1)= 1+3=4(-2) = 2
choice-2: start a new array 
-2
current_sum = 2
max_sum = max(4,2) = 2

index-4: 4
choice-1 : extend the array 
    2+(-1)= 1+3=4-2=2+4=6

choice-2:start a new array 
4
current_sum = 6
max_sum = max(4,6) = 6

formula for current_sum 
current_sum = max(arr[i],current_sum+arr[i])
max_sum = max(max_sum,current_sum)
'''
# arr = [2,-1,3,-2,4]
#     #  0  1 2  3 4

# current_sum = arr[0]
# max_sum = arr[0]
# for i in range(1,len(arr)): #1,2,3,4
#     #either continue with old subarr
#     #for start a new sub arr
#     current_sum = max(arr[i],current_sum+arr[i])
#     max_sum = max(max_sum,current_sum)

'''
problem: Maximum winning streak 

A cricket player gains or losses 
points in each match:

positive ---> won points 
negative ---> lost points 

the coach wants to find the longest continuous 
winning streak with maximum performance 

but insted pf returing tyhe sum,
return the:

maximum score 
starting index 
Ending index
Example

input:
scores = [-2,4,-1,5,-3,2]
 
output:

maximum score = 8 
start index = 1
End Index = 3

'''
scores = [-2, 4, -1, 5, -3, 2]

max_sum = scores[0]
curr_sum = scores[0]

start = end = 0
temp_start = 0

for i in range(1, len(scores)):

    if curr_sum + scores[i] < scores[i]:
        curr_sum = scores[i]
        temp_start = i
    
    else:
        curr_sum += scores[i]

    if curr_sum > max_sum:
        max_sum = curr_sum
        start = temp_start
        end = i

print("Maximum Score =", max_sum)
print("Start Index =", start)
print("End Index =", end)
'''
problem:5
Maximum product subarray 
input:[2,3,-2,4]
output:6    2*3
print(index)
'''
