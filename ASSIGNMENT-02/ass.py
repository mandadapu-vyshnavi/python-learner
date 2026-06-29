1.
#CLASSROOM CLAP COUNTER 

#during a school event,students clap after every performence.
#your given 
#->total number of performances N
#--->number of claps for each performance
#find 
# total claps 
#average claps for performance

n = int(input("Enter number of performances: "))

total = 0

for i in range(n):
    claps = int(input("Enter claps: "))
    total = total + claps

average = total / n

print("Total claps =", total)
print("Average claps =", average)

'''
Problem 2: Mobile Battery Warning Problem Statement A mobile phone battery decreases every hour.
You are given: 
•Initial battery percentage
.Battery usage per hour 
Keep reducing battery until it becomes less than or equal to 20
'''
battery = int(input("Enter initial battery percentage: "))
usage = int(input("Enter battery usage per hour: "))

hour = 0

while battery > 20:
    print("Hour", hour, "- Battery:", battery, "%")
    
    battery = battery - usage
    hour = hour + 1

print("Warning! Battery is low:", battery, "%")


'''
Problem 3: Lucky Bus Ticket Problem Statement A bus conductor checks ticket numbers.
A ticket is called lucky if: 
• It is divisible by both 3 and 5
Given a ticket number N, determine whether it is lucky.
'''
# Lucky Bus Ticket Program

ticket = int(input("Enter ticket number: "))

if ticket % 3 == 0 and ticket % 5 == 0:
    print("Lucky Ticket")
else:
    print("Not a Lucky Ticket")

'''
Problem 4: Water Bottle Tracker Problem Statement A fitness app tracks daily water intake.
 You are given:
   • Number of glasses consumed each hour
     Stop counting when total glasses become greater than or equal to 8.
'''

# Water Bottle Tracker Program

total = 0
hour = 1

while total < 8:
    glasses = int(input("Enter glasses consumed in hour " + str(hour) + ": "))
    
    total = total + glasses
    
    print("Total glasses consumed:", total)
    
    hour = hour + 1

print("Goal reached!")