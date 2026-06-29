'''
Problem 1: Alternate Index Sum
Problem Statement
You are given a list of integers. Find the sum of elements present at even
indexes and the sum of elements present at odd indexes separately. Print
both sums.
Input Format
• 
• 
The first line contains an integer N representing the size of the list.
The second line contains N space-separated integers.
Output Format
• 
Print two integers: Sum of even indexed elements and Sum of odd
indexed elements.
Constraints
• 
• 
1 <= N <= 105-103 <= arr[i] <= 103

'''
n = int(input("Enter the N"))
arr = list(map(int, input().split()))

even_sum = 0
odd_sum = 0

for i in range(n):
    if i % 2 == 0:
        even_sum += arr[i]
    else:
        odd_sum += arr[i]

print("Even Index Sum:", even_sum)
print("Odd Index Sum:", odd_sum)