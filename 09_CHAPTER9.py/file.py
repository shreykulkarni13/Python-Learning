st = "Shrey you can do it!!"

f = open("file.txt", "w")


f.write("shrey\n")

f.write(st)


f.close

f = open("file.txt", "r")

lines = f.readlines()
print(lines)

f.close