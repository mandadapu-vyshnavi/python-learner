'''
problem -3
  count the vowels in the string:

  s = "Harika"
  vowels = a,i 


  '''


# s="harika"
# count=0
# for i in s:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#         count+=1
# print(count)

   
   

# s = "harika"
# count = 0
# for  i in s:
#     if i in "aeiou":
#       count+=1
# print(count)

# set = {1,2,3,4,4}
# print(set)


# 4.find the frequency of the characters
# s ="banana"
# target = "a"
# frequency = s.count(target)
# print(frequency)


text = input("enter some text") # hello
target = input("enter the target") # 1
count = 0
for ch in text:
    if ch == target:
        count = count+1
print(count)


