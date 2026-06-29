'''
Problem 1: Secret Message Decoder
A spy agency stores encrypted messages as strings. A message is
considered valid if every character appears exactly the same number of
times.
You are allowed to remove at most one character from the string. Determine
whether the message can become valid.
Input Format
• 
A single string s
Output Format
• 
• 
Print "YES" if the string can become valid
Otherwise print "NO
'''
s = input()

freq = {}

for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

counts = list(freq.values())

for i in range(len(counts)):
    temp = counts[:]
    temp[i] -= 1

    if temp[i] == 0:
        temp.pop(i)

    if len(set(temp)) == 1:
        print("YES")
        break
else:
    if len(set(counts)) == 1:
        print("YES")
    else:
        print("NO")