'''
Pattern Problems
Problem 1: Binary Triangle Pulse
Problem Statement: Given an integer N, print a triangle where values alternate between 1 and 0
row-wise. The first value always starts with 1.
Input Format: First line contains integer N.
Output Format: Print the required binary triangle.
Constraints:1 ≤ N ≤ 50
'''
n = int(input("Enter N: "))

for i in range(1, n + 1):

    # Decide starting value
    if i % 2 == 1:
        val = 1
    else:
        val = 0

    # Print values in row
    for j in range(i):
        print(val, end=" ")

        # Change 1 to 0 or 0 to 1
        val = 1 - val

    print()


'''
Problem 2: Cross Matrix Pattern
Problem Statement: Given an integer N, print an N × N matrix pattern where * appears on both
diagonals, and remaining positions contain -.
Input Format: First line contains integer N.
Output Format: Print the cross matrix.
Constraints:3 ≤ N ≤ 50
'''
n = int(input("Enter N:"))

for i in range(n):
    for j in range(n):

        # Main diagonal OR Secondary diagonal
        if i == j or i + j == n - 1:
            print("*", end=" ")
        else:
            print("-", end=" ")

    print()

    '''
Problem 3: Wave Number Pyramid

Problem Statement: Given an integer N, print numbers in wave pyramid format. Odd rows should
print increasing order, and even rows should print decreasing order.
Input Format: First line contains integer N.
Output Format: Print the pattern.
Constraints:1 ≤ N ≤ 20
'''
n = int(input("Enter N:"))

for i in range(1, n + 1):

    # Odd row → increasing
    if i % 2 == 1:

        for j in range(1, i + 1):
            print(j, end=" ")

    # Even row → decreasing
    else:

        for j in range(i, 0, -1):
            print(j, end=" ")

    print()

    '''
    Problem 4: Alphabet Hourglass
Problem Statement: Given an integer N, print an alphabet hourglass pattern.
Input Format: First line contains integer N.
Output Format: Print the pattern.
Constraints:1 ≤ N ≤ 26
    '''




'''
Problem 5: Spiral Border Box
Problem Statement: Given an integer N, print a square border pattern where outer border contains 
* and inner area contains numbers representing layer depth.
Input Format: First line contains integer N.
Output Format: Print the pattern.
Constraints:3 ≤ N ≤ 15
'''
n = int(input("Enter the N:"))

for i in range(n):
    for j in range(n):

        # check border
        if i == 0 or j == 0 or i == n-1 or j == n-1:
            print("*", end=" ")

        else:
            layer = min(i, j, n-1-i, n-1-j) + 1
            print(layer, end=" ")

    print()

    #STRING PROBLEMS:
    '''
   Problem 6: Alternate Case Builder
Problem Statement: Given a string S, convert characters at even index to uppercase and characters
at odd index to lowercase.
Input Format: First line contains string S.
Output Format: Print modified string.
Constraints:1 ≤ |S| ≤ 10^5 
    '''
s = input()
result = ""

for i in range(len(s)):
    if i % 2 == 0:
        result += s[i].upper()
    else:
        result += s[i].lower()

print(result)

'''
Problem 7: Frequency Leader
Problem Statement: Given a string S, find the character having maximum frequency. If multiple
characters have same frequency, print the lexicographically smallest one.
Input Format: First line contains string S.
Output Format: Print the required character.
Constraints: 1 ≤ |S| ≤ 10^5
'''

from collections import Counter

s = input()
c = Counter(s)

max_freq = max(c.values())

result = min(ch for ch in c if c[ch] == max_freq)

print(result)