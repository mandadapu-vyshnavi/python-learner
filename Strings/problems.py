# '''
# check whether a character is alphabet or not 

# Logic flow :

# read the character --->
# ASCII--> chr(ch)--> int -- string 
# ord (ch) --> string -- int 

# A-z ==>65 - 90
# a-z ==>97 - 122

# ch = input()
# asci = ord(ch)

# if(65 <= asci <=90) or (97<=asci <=122):
#       print(alphabet)

      
# '''
# ch = input("Enter a character: ")

# if (ord(ch) >= 65 and ord(ch) <= 90) or (ord(ch) >= 97 and ord(ch) <= 122):
#     print("It is an alphabet")
# else:
#     print("It is not an alphabet")

'''
# Find the length of the string without using len()
# logic :
#           1. Initialize a count = 0 
#                   |
#           2.traverse the string 
#                   |
#           3.Increment the counter for each char 
#                   |
#           4.print(counter)

# '''

# Find length of string without using len()

# s = input("Enter a string: ")

# count = 0

# for i in s:
#     count = count + 1

# print("Length of string is:", count)


# '''
# Toggle each character:

# logic Flow :
#           1. Traverse Each Character 
#                     |
#           2. If uppercase -> convert to lower 
#                     |
#           3. else lowercase ---> uppercase 
# Example :
# PyThon ---> pYtHON 
 
# '''

string = input("enter the string:")

result = ""
for ch in string:
    if ch.isupper():
        result += ch.lower()
    else:
        result = result+ch.upper()
print(result)



'''
problem 4:
Remove the vowels from the string 
Example:input: Hello
output: Hll

'''
# Remove vowels from a string

s = input("Enter a string: ")
#string = "H E L L 0 "
     # CH =0 1 2 3 4 

result = ""

for ch in s:
    
    # Check vowel
    if ch not in "aeiouAEIOU":
        result = result + ch

print( result)

'''


problem 5:
Remove all characters except alphabets 

Example:
input: "he123@lo"
output:hello
Logic Flow :
            1.Traverese over the string 
                       | 
            2.keep only the alphabets

Input = h e 1 2 3 @ 1 o
  i   = 0 1 2 3 4 5 6 7 

'''

s = "he123@lo"

result = ""

for ch in s:
    if ('a' <= ch <= 'z') or ('A' <= ch <= 'Z'):
        result = result + ch

print(result)

'''
problem 6

remove spaces without using strig
Example:
input : Hell o 
outut :Hello

'''
s = "hell o"

result = ""

for ch in s:
    if ch != " ":
        result = result + ch

print(result)

'''
problem 7:
remove the brackets from algebric expressions 
Example:
input: (a+b)*{c+d}
output: a+b*c+d

'''

expression = input()
 
result = ""

for ch in s:
    if ch != '(' and ch != ')' and ch != '{' and ch != '}':
        result = result + ch

print(result)

'''
problem:8
sum of numbers in a string:

input : hell123o
output : 6

'''
s = "hello1230"
total = 0 

for ch in s:
    if ch.isdigit():
        total += int(ch)
print(total)

'''
problem: 9
capitalize the first and last character of a world 

Example:
input : hello World 
output : HellO WorlD

'''
string = input("Enter the string")

words = string.split()

result = []

for word in words:


    #single character 
    if len(word) == 1:
       result.append(word.upper())

    else:
        new_word = word[0].upper()
        word[1:-1]
        word[-1].upper() 

        
        result.append(new_word)

print(" ".join(result))


'''
Check anagram 

input: SILENT -->LISTEN 

'''
s1 = "SILENT"
s2 = "LISTEN"

# convert to same case
s1 = s1.lower()
s2 = s2.lower()

# check anagram by sorting
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")