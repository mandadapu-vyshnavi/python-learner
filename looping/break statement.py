











'''
# example:
 
while i<=10:
    if i == 5:
        break 
    i += 1

#continue: skips the current iteration

for i in range(1,11):
    if i ==5:
        continue
    print(i)

 #pass:do's nothing (provides the placeholder for ) 

for i in range(1,11):
    pass

'''

# by using pass,break and continue in the same program 

password = "harshu@123"

while True:
    entered = input("Enter password: ")

    if entered == "":
        pass

    if entered != password:
        print("Wrong password")
        continue

    print("Login successful")
    break

'''
#summary 

diff btw for and while 

for : used when num of iterations are known 
best for interating over the sequences 

while : unknown num of iterations 
best for condititon controlled loops 
best for condition based repetation 
it executes untill the condition is true 

Q2: wt makes the loop infinite ?
when condition mets falsw becomes an infinite loop

Q3: can we else with while ?

i = 1 
while i <= 3:
    print(i)
    i += 1
else:
    print("loop is finished")

Note: Else wont work if there is a break statement








'''