'''
Problem 2: Merge Two Sorted Arrays
Problem Statement: You are given two sorted arrays. Merge them into a single sorted
array using the Two Pointers technique.
Input Format:
First line: N (size of first array)
Second line: N sorted integers
Third line: M (size of second array)
Fourth line: M sorted integers
'''
n = int(input())
arr1 = list(map(int, input().split()))

m = int(input())
arr2 = list(map(int, input().split()))

i = 0
j = 0
result = []

while i < n and j < m:
    if arr1[i] < arr2[j]:
        result.append(arr1[i])
        i += 1
    else:
        result.append(arr2[j])
        j += 1

while i < n:
    result.append(arr1[i])
    i += 1

while j < m:
    result.append(arr2[j])
    j += 1

print(*result)

