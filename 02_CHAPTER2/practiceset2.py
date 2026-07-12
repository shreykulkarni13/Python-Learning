# PRACTICE SET 2 

# Q.1 Write a python program to add two number

a = 5
b = 10
print ("sum of a and b is:", a + b)

# ---------------------------------------------------------------------------------------------#


# #  4. Use comparison operator to find out whether ‘a’ given variable a is greater than
# # ‘b’ or not. Take a = 34 and b = 80

a = int(input("Enter the  value of a: "))
b = int(input("Enter the value of b: "))

if a>b: 
    print ("a is greater than b ")

if a<b:
    print("a is smaller than b.")

if a == b:
    print("a is equal to b.")


# -----------------------------------------------------------------------------------------------------------#

# 5. Write a python program to find an average of two numbers entered by the user.

m = float(input("Enter number 1: "))
n = float(input("Enter number 2:"))

average = ("Average of given two numbers is: ", (m+n)/2)


print(average)
