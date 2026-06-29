'''
1. Split Array Largest Sum Problem Statement Given an integer array nums and an integer k , split nums into k non-empty contiguous subarrays such that the largest sum among these subarrays is minimized. 
Return the minimized largest sum. Input Format • 
• First line contains integer Second line contains N N space-separated integers Third line contains integer K Output Format Print the minimized largest subarray sum. Constraints 1 ≤ N ≤ 10^5 1 ≤ nums[i] ≤ 10^6 1 ≤ K ≤ N Visible Test Cases Test Case 1 Input: 5 7 2 5 10 8 2 Output: 18 Test Case 2 Input: 5 1 2 3 4 5 2 Output: 9
 Approach to Solve  
• Binary Search on answer Greedy partition validation
'''
n = int(input())
a = list(map(int, input().split()))
k = int(input())

l = max(a)
r = sum(a)

while l < r:
    m = (l + r) // 2
    s = 0
    c = 1

    for x in a:
        if s + x > m:
            c += 1
            s = x
        else:
            s += x

    if c <= k:
        r = m
    else:
        l = m + 1

print(l)
'''
2. Maximum Sum of 3 Non-Overlapping Subarrays Problem Statement Given an integer array of length nums and integer k ,
 find three non-overlapping subarrays k having maximum total sum.
Return the starting indices of the three subarrays.
If multiple answers exist, return lexicographically smallest answer. Input Format
• • • First line contains integer Second line contains N N space-separated integers Third line contains integer K Output Format Print 3 space-separated indices. Constraints 1 ≤ N ≤ 2×10^4 1 ≤ nums[i] ≤ 10^5 1 ≤ K ≤ N/3 Visible Test Cases Test Case 1 Input: 8 1 2 1 2 6 7 5 1 2 Output: 0 3 5Test Case 2 Input: 9 4 5 10 6 11 17 4 5 6 1 Output: 2 4 5 Approach to Solve
• • • Prefix Sum Sliding Window Left/Right best window tracking
'''
n = int(input())
a = list(map(int, input().split()))
k = int(input())

w = []
s = sum(a[:k])
w.append(s)

for i in range(k, n):
    s += a[i] - a[i-k]
    w.append(s)

m = len(w)

left = [0] * m
best = 0
for i in range(m):
    if w[i] > w[best]:
        best = i
    left[i] = best

right = [0] * m
best = m - 1
for i in range(m - 1, -1, -1):
    if w[i] >= w[best]:
        best = i
    right[i] = best

ans = [0, 0, 0]
mx = 0

for j in range(k, m - k):
    i = left[j - k]
    l = right[j + k]
    total = w[i] + w[j] + w[l]

    if total > mx:
        mx = total
        ans = [i, j, l]

print(*ans)
