'''
Problem 1 — Recursive Array Product Difficulty: Medium PROBLEM STATEMENT Given an array of Do not use loops.
 N integers, recursively calculate the product of all elements. 
INPUT FORMAT • • First line contains integer Second line contains OUTPUT FORMAT N 
space-separated integers Print the product of all elements.
 CONSTRAINTS 1 ≤ N ≤ 20 
   ≤ arr[i] ≤ 100
     EXAMPLE Input: 5
       1 2 3 4 5
         Output: 120 
         EXPLANATION 1 × 2 × 3 × 4 × 5 = 120
'''
def product(arr, n):
    if n == 0:
        return 1
    return arr[n-1] * product(arr, n-1)

n = int(input())
arr = list(map(int, input().split()))

print(product(arr, n))