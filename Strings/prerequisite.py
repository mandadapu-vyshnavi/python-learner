# '''
# count the frequency of the characters 
# Example:
# input: aaabc 
# output:
# a:3
# b:1
# c:1
# dict = {'a':10,'b':3}
# '''

string = input("enter the string")

freq = {}

for ch in string:
    if ch in freq:
        freq[ch] +=1 
    else:
        freq[ch] = 1

for key in freq:
    print(freq[key])


'''
Find the maximum freq character?
Example:
input:
aaabcd

a:3
b:1
c:1
d:1

'''
srting = "Enter the input"

freq = {}

for ch in  string:
     if ch in freq:
         freq [ch] =+1
     else:
         freq[ch] = 1

max_freq = 0
nax_char = ""

for key in  freq:
    if freq[key] > max_freq:
       #freq[a] > 0
       max_freq = freq[key]
       max_char = key 

print(max_freq)


    