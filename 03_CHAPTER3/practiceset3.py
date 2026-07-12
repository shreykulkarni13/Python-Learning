# 1. Write a python program to display a user entered name followed by Good
# Afternoon using input () function.

name = input('take name from user:')

print (f"Good Afternoon,{name}")

print ("-----------------------------------------------------------")

# 2. Write a program to fill in a letter template given below with name and date.

letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''

Name = input("Enter your name: ")
Date = input("Enter the date: ")

letter = letter.replace("<|Name|>", Name)
letter = letter.replace("<|Date|>", Date)

print(letter)

print ("-----------------------------------------------------------")

abc = 'harry is good boy'

print (abc.replace("harry", "shrey"))
