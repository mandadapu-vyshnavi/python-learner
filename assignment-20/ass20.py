'''
Smart Locker System 
Problem Statement 
A company has developed a Smart Locker System for employees. Each locker has: 
Locker ID 
Owner Name 
Secret PIN Number of times the locker was accessed 
The company wants to secure the locker data using Encapsulation. 
You need to design a class 
SmartLocker where: 
Secret PIN and access count must be private. 
Users can:  
Verify PIN 
Change PIN 
View locker details safely 
Access the locker 
If the entered PIN is correct, access is granted and access count increases. 
Input Format 
First line contains: locker_id , 
Second line contains integer owner_name , pin Q — number of operations. 
Operations can be: 
ACCESS entered_pin: Access the locker. 
CHANGE old_pin new_pin: Change the locker PIN.
DETAILS: Print locker details. 
Output Format 
For each operation: 
ACCESS: Print "Access Granted" if PIN is correct, otherwise print "Invalid PIN". 
CHANGE: Print "PIN Changed Successfully" if old PIN matches, otherwise print "Incorrect Old PIN". 
DETAILS: Print: 
LockerID: <id> 
Owner: <owner> 
AccessCount: <count> 
Constraints 
 1 <= Q <= 100 
 PIN contains exactly 4 digits Visible Test Case Input: 101 Rahul 1234 5 ACCESS 1234 ACCESS 0000 CHANGE 1234 5678 ACCESS 5678 DETAILS 
 Output: Access Granted Invalid PIN PIN Changed Successfully Access Granted LockerID: 101Owner: Rahul AccessCount: 2 Hidden Test Case Input: 202 Anjali 1111 4 ACCESS 2222 CHANGE 0000 9999 ACCESS 1111 DETAILS 
 Output: Invalid PIN Incorrect Old PIN Access Granted LockerID: 202 
 Owner: Anjali AccessCount: 1
'''
class SmartLocker:
    def __init__(self, lid, owner, pin):
        self.lid = lid
        self.owner = owner
        self.__pin = pin
        self.__count = 0

    def access(self, pin):
        if pin == self.__pin:
            self.__count += 1
            print("Access Granted")
        else:
            print("Invalid PIN")

    def change(self, old, new):
        if old == self.__pin:
            self.__pin = new
            print("PIN Changed Successfully")
        else:
            print("Incorrect Old PIN")

    def details(self):
        print("LockerID:", self.lid)
        print("Owner:", self.owner)
        print("AccessCount:", self.__count)


lid, owner, pin = input().split()
locker = SmartLocker(lid, owner, pin)

q = int(input())

for _ in range(q):
    s = input().split()

    if s[0] == "ACCESS":
        locker.access(s[1])

    elif s[0] == "CHANGE":
        locker.change(s[1], s[2])

    else:
        locker.details()