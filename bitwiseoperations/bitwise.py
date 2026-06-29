# bitwise OR
# 1  if any one bit is 1
'''
A B A&B


'''




# Bitwise XOR --> IMP interviews
# same bits --> 0
# difff bits --> 1

#1 IF BOTH BITS ARE DIFFERENTS
'''
A B  A^B
0 0  0
0 1  1
1 1  0
1 0  1

# '''

# print(6^2)  #4
# # swap the numbers without using a 3rd varaible
# a = 10
# b = 35
# a,b= b,a
# print(a)
# print(b)

# a = 5
# b = 3
# a = a+b
# #a =5 +3
# b = a-b
# #a =8-3
# a = a-b
# #a = 8 - 5 =>3
# print(a,b)
# performs the same operations using xor
a = 5
b = 3
a = a^b # a = 5^3 ---->6

b = a^b # a = 6^3 ---->5
a = a^b # a =  6^5
print(a,b)



# bitwise not
# 0 --->1
# 1----->0
print(~5) #-6
# ~ n = -(n+1)
print(~10) #-11
# low level memory operations


# << left shift operator
#rule--> shift the bits to 
''''
5 --> 0 1 0 1
<< -->1 0 1 0 --->
'''
print(5<<1) #10
#formula ==> n<<k = n*2^k
#Right shift : shift the bits to right
print(8>>1)
# formula = n>>k - n/2^k
print(16>>2)
print(12>>6)
print(13>>7)
print(17>>8)
