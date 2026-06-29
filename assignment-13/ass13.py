'''
1. Rainwater Storage Between Buildings 
(Trapping Rain Water)
A city is designing a smart drainage system for a street where buildings have
different heights. After heavy rainfall, water gets trapped between taller
buildings.
You are given an array where each element represents the height of a
building. Your task is to calculate the total amount of rainwater that can be
stored between the buildings after rainfall.
Input Format
• 
• 
First line contains an integer 
Second line contains 
heights.
• 
N — number of buildings.
N space-separated integers representing buildin
'''
n = int(input())
arr = list(map(int, input().split()))

left = [0] * n
right = [0] * n

left[0] = arr[0]
for i in range(1, n):
    left[i] = max(left[i-1], arr[i])

right[n-1] = arr[n-1]
for i in range(n-2, -1, -1):
    right[i] = max(right[i+1], arr[i])

water = 0

for i in range(n):
    water += min(left[i], right[i]) - arr[i]

print(water)