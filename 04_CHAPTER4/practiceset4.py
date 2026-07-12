# 1. Write a program to store seven fruits in a list entered by the user.

fruits = []

f1 = input("Enter fruit 1: ")
fruits.append(f1)

f2 = input("Enter fruit 2: ")
fruits.append(f2)           

f3 = input("Enter fruit 3: ")
fruits.append(f3)   

f4 = input("Enter fruit 4: ")                       
fruits.append(f4)

f5 = input("Enter fruit 5: ")
fruits.append(f5)

f6 = input("Enter fruit 6: ")
fruits.append(f6)

f7 = input("Enter fruit 7: ")
fruits.append(f7)

print (fruits)

print ("------------------------------------------------------------------------------- ")

# 2. Write a program to accept marks of 6 students and display them in a sorted
# manner.

marks = []

m1 = int(input("Enter marks of student 1: "))
m2 = int(input("Enter marks of student 2: "))
m3 = int(input("Enter marks of student 3: "))
m4 = int(input("Enter marks of student 4: "))
m5 = int(input("Enter marks of student 5: "))
m6 = int(input("Enter marks of student 6: "))

marks.append(m1)
marks.append(m2)
marks.append(m3)
marks.append(m4)
marks.append(m5)
marks.append(m6)

marks.sort()

print (marks)


print ("------------------------------------------------------------------------------- ")


number = (1,25,56,64,512,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20)

print (number)

a = number.count(1 )
print (a)

print (number)

print ("------------------------------------------------------------------------------- ")

x = (1, 8, 2, 9)

s = sum (x)

print (s)

print ("------------------------------------------------------------------------------- ")

# 5. Write a program to count the number of zeros in the following tuple:


t = (7, 0, 8, 0, 0, 9)

c = t.count(0)
print (c)
