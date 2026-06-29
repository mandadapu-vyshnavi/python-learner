'''
Problem 1: Rotate Array by K Positions
Problem Statement
Given a list of integers and a value K, rotate the list to the right by K positions.
Input Format
First line contains integer N.
Second line contains N space-separated integers.
Third line contains integer K
'''
n = int(input("Enter array values"))
arr = list(map(int, input().split()))
k = int(input())

k = k % n

result = arr[-k:] + arr[:-k]

print(*result)

''''
Problem 2: Find Missing Number
Problem Statement
You are given N-1 distinct numbers from 1 to N. Find the missing number.
Input Format
First line contains integer N.
Second line contains N-1 space-separated integer
'''
n = int(input("Enter the missing numbers"))
arr = list(map(int, input().split()))

total = n * (n + 1) // 2
missing = total - sum(arr)

print(missing)

'''
Problem 3: Maximum Difference Between Two Elements
Problem Statement
Given a list of integers, find the maximum difference between two elements such that
the larger element appears after the smaller element.
Page 2 of 5
Input Format
First line contains integer N.
Second line contains N space-separated integers
'''
n = int(input("Enter the difference betweeen two numbers"))
arr = list(map(int, input().split()))

max_diff = 0

for i in range(n):
    for j in range(i + 1, n):
        if arr[j] > arr[i]:
            max_diff = max(max_diff, arr[j] - arr[i])

print(max_diff) 

'''
Problem 4: Check if Array is Sorted
Problem Statement
Given a list of integers, determine whether the array is sorted in non-decreasing order.
Print "Sorted" if true, otherwise print "Not Sorted".
Input Format
First line contains integer N.
Second line contains N space-separated integers
'''
n = int(input("Enter the sorted array"))
arr = list(map(int, input().split()))

if arr == sorted(arr):
    print("Sorted")
else:
    print("Not Sorted")

'''
Problem 5: Find Element Appearing Once
Problem Statement
In a list, every element appears twice except one element. Find that unique element.
Input Format
First line contains integer N.
Second line contains N space-separated integers 
'''
n = int(input("Elements appearing once"))
arr = list(map(int, input().split()))

for i in arr:
    if arr.count(i) == 1:
        print(i)
        break