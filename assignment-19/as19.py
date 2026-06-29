'''
Problem 1 — Student Information System 
Problem Statement
Create a class Student to store and display student details.
Requirements 
Create instance variables: name , roll_no ,marks 
Use constructor to initialize values. 
Create an instance method marks 
▪ display_details() to print student details. 
Create another instance method is_passed() : 
▪ return "Passed" if marks >= 35 
otherwise return "Failed" 
Example Data Sample Input: Rahul 101 78 
Sample Output: Name: Rahul Roll No: 101 Marks: 78 Result: Pas
'''
class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

    def is_passed(self):
        if self.marks >= 35:
            return "Passed"
        return "Failed"


name = input()
roll_no = int(input())
marks = int(input())

s = Student(name, roll_no, marks)

s.display_details()
print("Result:", s.is_passed())