'''
it contains at least:
1.Upper case letter 
2.1 lower case
3.1 digit 
4.one special char
5.length should be 8 digits

Example:
input: vyshu@123
output: invalid

'''

password = input()

upper = any(ch.isupper() for ch in password)
lower = any(ch.islower() for ch in password)
digit = any(ch.isdigit() for ch in password)
special = any(not ch.isalnum() for ch in password)
length = len(password) >= 8

print("Valid Password" * (upper and lower and digit and special and length) or "Invalid Password")



'''
#String compression :
input : aaabbbcde
output : a3b3cde

'''
string = input()

freq = " "

for ch in string:
    if ch in freq:
        freq[ch] +=1 
    else:
        freq[ch] = 1
print("compresed string:" freq)