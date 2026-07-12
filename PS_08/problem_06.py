def convert(i):
    c = i*2.54
    return c

i = float(input("Enter lenght in inches: "))

print(f"Lenght in cm is: {convert(i)}")