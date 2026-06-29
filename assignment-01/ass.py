'''
Problem 1: Smart Salary Bonus Checker A company gives bonuses based on employee salary and experience. Rules: If experience is greater than or equal to 5 years: Salary below 30,000 → 20% bonus; Salary between 30,000 and 50,000 → 15% bonus; Salary above 50,000 → 10% bonus. Otherwise: Flat 5% bonus. Display the bonus amount and final salary. Concepts: Variables, Typecasting, Nested conditions, Arithmetic operators Sample Input: Enter salary: 45000
Enter experience: 6 
Sample Output: Bonus = 6750.0
Final Salary = 51750.0
'''
s = float(input())
e = int(input())

if e >= 5:
    if s < 30000:
        b = s * 0.20
    elif s <= 50000:
        b = s * 0.15
    else:
        b = s * 0.10
else:
    b = s * 0.05

print("Bonus =", b)
print("Final Salary =", s + b)

'''
Problem 2: Electricity Bill Generator Calculate electricity bill using the following conditions: First 100 units 
→ ₹2/unit;Next 200 units → ₹5/unit; Above 300 units → ₹8/unit. 
 If total bill exceeds ₹3000, add 10% surcharge. Concepts: Variables, Conditional statements, Arithmetic operators, 
 Nested if Sample Input: Enter units: 450 Sample Output: Electricity Bill = 3200
 Surcharge Applied Final Bill = 3520.0
'''
u = int(input())

if u <= 100:
    bill = u * 2
elif u <= 300:
    bill = 100 * 2 + (u - 100) * 5
else:
    bill = 100 * 2 + 200 * 5 + (u - 300) * 8

if bill > 3000:
    bill = bill + bill * 0.10
    print("Electricity Bill =", bill / 1.10)
    print("Surcharge Applied")
    print("Final Bill =", bill)
else:
    print("Electricity Bill =", bill)
    print("Final Bill =", bill)