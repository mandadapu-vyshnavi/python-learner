'''
Problem 1 — Rotate Array to Right
Problem Statement
You are given an array of N integers and an integer K. Rotate the array to the
right by K positions.
Rotation means:
The last element moves to the front.
All other elements shift one position to the right.
Print the final rotated array.
Input Format
First line contains integer T — number of test cases.
For each test case: 
First line contains integers N and K
Second line contains N space-separated integer
'''
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    k = k % n

    arr = arr[-k:] + arr[:-k]

    print(*arr)