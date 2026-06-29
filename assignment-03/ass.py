'''
Easy Level Problem – Binary Stair Pattern
Problem Statement
A digital display system prints a staircase pattern using binary digits (0 and 1).
Given an integer N, print a pattern such that: 
.Each row starts with 1 
.Digits alternate between 1 and 0
.Number of elements in each row equals the row number Input Format Single integer N
'''
n = int(input("Enter N: "))

for i in range(1, n + 1):
    for j in range(i):
        if j % 2 == 0:
            print(1, end="")
        else:
            print(0, end="")
    print()

'''
Medium Level Problem – Zig-Zag Number Wave
Problem Statement
A puzzle game creates a zig-zag wave pattern using numbers.
Given an integer N, print numbers in the following way: 
• • Odd rows should print numbers in increasing order
Even rows should print numbers in decreasing order
Input Format 
Single integer N
'''

n = int(input("Enter N: "))

for i in range(1, n + 1):

    # Odd rows → increasing order
    if i % 2 != 0:
        for j in range(1, i + 1):
            print(j, end="")

    # Even rows → decreasing order
    else:
        for j in range(i, 0, -1):
            print(j, end="")

    print()