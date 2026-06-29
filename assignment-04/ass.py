'''
Problem 1: Hollow Inverted Right Triangle
Problem Code: HOLLOWUP 
Problem Statement
You are given an integer ( N . Print the upper hollow triangle pattern using stars * ) and spaces. The pattern follows these rules:
• The first row should contain all stars.
The first column should always contain a star.
The last column of every row should contain a star.
The remaining positions should contain spaces.
'''

n = int(input())

for i in range(n):
    for j in range(n - i):

        # Print stars for:
        # first row, first column, last column
        if i == 0 or j == 0 or j == (n - i - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()
