# '''
# 1 
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
# '''

# n = int(input("enter the rows"))


# for row in range(1,n+1):
#     for col in range(row):
#         print(row, end=" ")
#     print()




# #example 6

# '''
# 5 4 3 2 1
# 5 4 3 2
# 5 4 3
# 5 4
# 5
# '''
# '''
# n = int(input())
# for i in range(n):
#     for j in range(n , i, -1):
#         print(j, end="")
#     print()
#       '''


# # example 7

# '''
# A
# B C
# D E F
# G H I J
# '''

# ch = 65
# for i in range(1, 5):
#     for j in range(i):
#         print(chr(ch), end=" ")
#         ch+=1
#     print()



#example 8 : odd number triangle
# '''
# 1 
# 1 3
# 1 3 5
#  1 3 5 7

#  '''
# n = int(input())
# for i in range(1, 9):
#     for j in range(1,i,2):
#        print(j,end=" ")
#        n = 2*n-1
#     print()


# eXAMPLE 9
       
'''    
              *
             *   *
           *   *   *
          *   *   *   *
        *   *   *   *   * 
       '''
'''
row  | spaces | Stars
 1     4        1
 2     3        2
 3     2         3
 '''
#spaces = n-1


# n=int(input())
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end=" ")
#     for k in range(i): 
#         print("*",end=" ")
# print()


'''
n = int(input())
for i in range(n):
    for j in range(n - i):
        if i == 0 or j == 0 or j == (n - i - 1):
            print("*", end=" ")
        else:
            print(" ", end="")
    print()
    
    '''


#
# N = int(input())
# energy = 0


# for i in range(1, N + 1):

    
#     if i % 2 == 0:
#         energy += 5

    
#     if i % 3 == 0:
#         energy -= 2

# print(energy)



checkpoint=int(input())
energy=0
for i in range(1,checkpoint+1):
    if i%2==0:
        energy+=5
    if i%3==0:
        energy-=2
print(energy)