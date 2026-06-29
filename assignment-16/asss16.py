'''
Problem 1 — Alternating Energy 
Difficulty: Easy | Topics: Arrays, Prefix Sum 
Problem Statement A robot moves through N charging stations. Each station gives or drains energy represented by an integer array A . 
The robot wants to find a continuous segment where: 
• Sum of energies at even indices of the segment 
Minus sum of energies at odd indices of the segment is maximum. Your task is to print this maximum alternating energy. 
Input Format • First line contains integer ◦ T — number of test cases. 
For each test case: 
First line contains integer 
◦ Second line contains  N integers
 Output Format Print the maximum alternating energy for each test case.
Constraints 
1 ≤ T ≤ 10 
1 ≤ N ≤ 10^5
-10^4 ≤ A[i] ≤ 10^4 Sample Input 1 5 4 2 5 3 1
 Sample Output 5
   Explanation: Possible segment: [4, 2, 5] . Alternating sum: = 7 . But best valid segment gives answer 5 . 4 - 2 + 5 Page 2 of 8Problem 2 — Locked 

'''
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    pos = neg = 0
    ans = -10**18

    for x in a:
        npos = max(x, neg + x)
        nneg = pos - x

        pos, neg = npos, nneg
        ans = max(ans, pos)

    print(ans)
    