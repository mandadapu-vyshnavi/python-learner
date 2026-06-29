# '''
#   strings:   one of the most important topic
#    it is collection of characters 
#    strings are the sequence of characters
#    Enclosed -->'','''''''',""
#    string is always immutable
#                        mutability
#                        /        \   
#                    mutable        immutable
#                     |                 |
#                     change           cant change(once u written cant been change)
# strings are immutable


# example: 
#  name = "aarika hari"
#  name[0] = "H"  --> error
#  #memomry space
#  memomoryindex starts from 0


#  "S T R I N G"
#   0 1 2 3 4 5

#   # accessing the elements 
#   str[0] 
  
  #  '''

name = "H a r i k a" 
     #  0 1 2 3 4 5

# print(name)
# print(name[0])
# # print(name[0])
# print(name[0:2])
# print(len(name))
# str = "college"
# print(len(str))

# slicing :

#str[Start,end,step]


# print(str[0:3])

'''
str = "C  O  L  L  E  G  E"  
      # 0  1  2  3  4  5  6
 #-7 -6 -5 -4 -3 -2 -1
str[-1:-4]
str[6:3]
    
str[-1]     # last character
str[2]     # ---> second character
str[10]   #index errpr

# commiting start
str[:3]   ---> cols



# C O L L E G E
# 0 1 2 3 4 5 6 
  c     l     e
  c   l   e   e
  


str[3:]  ---> lege
  # step slicing:
   str [0:6:2]  ---->CLE
   str [0:6:1]     --->colleg

   # revese  your name
   #  
# str = " A R I K A  H"
# str[0]
'''

# name = "harika"
# print(name[::-1])


# string traversal:

# name = "c h a l a p a t h i"
# for i in range()
# for i in sequence()

# for i in name:
#     print(i)   

# for i in range(len(name)):  # 10
                            
#     print(name[i])


# ch = "chalapathi"
# for i in range(len(ch)):
#    print(ch,ch[i])
# print(ch.upper())
# print(ch.lower())

# # Title()        ---> First letter capital
# # str = "python programming"
# print(ch.title())
# print(ch.capitalize())


# # replace
# text = " I love programming"
# print(text)
# replaced_text = text.replace("love","hate")
# print(replaced_text)

# fruit = "banana"
# # FIND THE FREQUENCY OF "a"



# # split()

# # searching inside th

# # using membersip operator



# # which is safe to use

# #string  formatting 
# name = "Vijay"
# age = 20
# #Escaping Characters or sequence

# print("hello \n world")
# print("hello \t  world")
# # R - strings (regex-regular expressions)

# path = "c:  //downloads/photos/pic.jpeg"
# '''
# r ---> 
# tells to your interpreter that  there 
# characters

# '''
#center----?
# print(text.center(40))
#task: create a string with your frnds names

# NAME = manish vijay ajay
# split the names to a list
# join the string"_"
## Traverse over the string and find the index
# of the person name starting with "A"
## print the person name
# count the len of the name & check "a" occurances
# print the frnd name with 30 spaces in center




# name = "Manish"
# print(name[::-1])
'''
                               logic
                                |
                  read the characeters from the end of the string
                                |
                     start adding each char(from end ) to a
                                |                               
                             print the var
Example:
          INPUT:  H E L L (TRAVERSE)
          OUTPUT : O L L E H 
              S = HELLO
                  01234
                   start = 4
                   end = -1
                   step =-1

              reverse = ""
              for i in range(len(S)-1, -1 -1):4,-1
              reverse =""
              print("step
              



# problem-2 palindrome
 "madam ==> "madam"

;                  logic 
                     |
              input of a word
                     |
             compare original and reversed
                     |
                palindrome or no



# '''
# n=input()
# reverse=""

# for i in range(len(n)-1,-1,-1):
#     reverse = reverse +n[i]
# if reverse == n:
#      print("it is a palindrome")
#      print(reverse)
# else:
#      print("it is not a palindrome")



original = input("enter the string")
reversed  = original[::-1]
if original == reversed:
     print("palindrome")
else:
     print("not palindrome")