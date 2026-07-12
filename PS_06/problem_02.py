# 2. Write a program to find out whether a student has passed or failed if it requires a
# total of 40% and at least 33% in each subject to pass. Assume 3 subjects and
# take marks as an input from the user.

subject1 = input("Enter the first subject: ")
subject2 = input("Enter the second subject: ")
subject3 = input("Enter the third subject: ")

marks1 = int(input(f"Enter marks in {subject1}: "))
marks2 = int(input(f"Enter marks in {subject2}: "))
marks3 = int(input(f"Enter marks in {subject3}: "))

total = (marks1 + marks2 + marks3) / 3

if (marks1 >= 33 and marks2 >= 33 and marks3 >= 33 and total >= 40):
    print ("passed")

elif (marks1 < 33 or marks2 < 33 or marks3 < 33 or total < 40):
    print ("failed")