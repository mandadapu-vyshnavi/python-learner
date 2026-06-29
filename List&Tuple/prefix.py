'''
prefix sum:one of the most important technique used to solve sub array problems
1.fast range sum queries 
2.optimization 
3.sliding windows alternative 
4.sub array problems 
5.competitive programming 

it redduces the repeated calculations and 
improves the time complexity 

what is prefix sum?
stores the cumulative sum of the elements from the beginning of the array to every index 

arr = [a0,a1,a2,a3,a4]

then:
profit[i] = arr[0]+arr[1]+arr[2]+....+arr[i]
'''

problem:1

arr = [2,4,1,7,3]
     # 0 1 2 3 4 

#find the sum from index 1 to 3 
#4+1+7 = 12
#slove in brute force 
arr = [2, 4, 1, 7, 3]

L = 1
R = 3

total = 0

for i in range(L, R + 1): #---> time complexity will be O(n)
    total += arr[i]

print(total)

# i = 1 total = 4 -->O(n)
# i = 2 total = 5 -->O(n)
# i = 3 total = 12
# sum(1,3)
# sum(0,3)
# sum(2,3) #complexity increases 

'''
prefix sum ----->>>>

arr = [2, 4, 1, 7, 3]
       0  1  2  3  4 
calucalte the prefix :

index   arr[i]    prefix[i]
0         2         2 
1         4         2+4=6
2         1         6+1=7
3         7         7+7=14
4         3         14+3+17 

prefix[i] = [2,6,7,14,17]

prefix[0] = 2 sum from 0 to 0 
prefix[1] = 6 sum from 0 to 1
prefix[2] = 7 sum from 0 to 2
prefix[3] = 14sum from 0 to 3
prefix[4] = 17sum from 0 to 4

prefix sum formula :
sum = prefix[R]-prefix[L-1]
special caseaa:::
if L == 0 
sum = prefix[R]

find sum from 1 to 3

R = 3
L = 1 

sum = profit[3]-profit[0]
sum = 14-2=12

4+1+7=12
'''
#program for prefix sum 

arr = [2, 4, 1, 7, 3]

prefix =[0] * len(arr)
prefix[0] = arr[0]

for i in range(1, len(arr)):
    prefix[i] = prefix[i - 1] + arr[i]

L = 1
R = 3 

if L == 0:
    ans = prefix[R]
else:
    ans = prefix[R] - prefix[L - 1]

print(ans)

'''
find the multiple range queries 
1-4 sum
2-5 
0-3
all queries in a single program 

'''
arr = [2, 4, 1, 7, 3, 5]

n = len(arr)

prefix = [0] * n
prefix[0] = arr[0]

for i in range(1, n):
    prefix[i] = prefix[i - 1] + arr[i]

queries = [
    (1, 4),
    (2, 5),
    (0, 3)
]

for L, R in queries:
    
    if L == 0:
        total = prefix[R]
    else:
        total = prefix[R] - prefix[L - 1]

    print(f"Sum from {L} to {R} = {total}")

'''
problem:3
Find the equilibrium index using prefix sum 
arr = [1,3,5,2,2]
       0 1 2 3 4

 left sum = 1+3 = 4   prefix[i-1]
 right sum = 2+2 = 4  totalsum - prefix[i]

 left sum ==right sum 
'''
# by using prefix sum 

arr = [1,3,5,2,2]
    #  0 1 2 3 4
n = len(arr)

prefix = [0] * n
prefix[0] = arr[0]

for i in range(1, n):
    prefix[i] = prefix[i - 1] + arr[i]

total_sum = prefix[-1]     

#find the equilibrium index 
for i in range(n):

    if i == 0:
        left_sum = 0
    else:
        left_sum = prefix[i-1]

    #right sum 
    right_sum = total_sum - prefix[i]

    #check for 
    if left_sum == right_sum:
        print("Equilibrium index",i)
