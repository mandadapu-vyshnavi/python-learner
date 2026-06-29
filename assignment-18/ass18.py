'''
Problem 1 — Cyclic Iterator Sum
Problem Statement 
Rahul creates an iterator for an array of integers and repeatedly accesses elements in cyclic order. Given an array of size N and an integer K , print the sum of the first iterator restarts from the beginning after reaching the last element.
Input Format 
 First line contains integer For each case: ◦ T (test cases).
 Line 1: Two integers ◦ 
 Line 2: N and K . N space-separated integers.
Constraints 1 ≤ T ≤ 100 | 1 ≤ N ≤ 10^5 | 1 ≤ K ≤ 10^9 | 1 ≤ Ai ≤ 10^4
Sample Input 2
 3 5
 1 2 3
 4 7
 5 1 2 4
Sample Output 
9
20 
Explanation: Case 1: Sequence generated is 1, 2, 3, 1, 2 . Total sum = 9. 
'''
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    s = sum(a)
    ans = (k // n) * s + sum(a[:k % n])

    print(ans)