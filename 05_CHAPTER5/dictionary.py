student = {
 "name" : "Shrey",
 "age" : 20,
 "gender" : "male",

}

print(student["name"])
 
N = student.get("name")

print (N)

K = student.keys()
print (K)

V = student.values()
print (V)

print (student)
student.update ({"name": "harry"})
print (student)

print (student.items())

student['name'] = 'shrey' 

print (student)

student["friends"] = 'nobody'

print (student)

student.update({"cgpa" : 9.29})
print (student)

del student["cgpa"]
print (student)

fruits ={
    "apple" : 10,
    "banana" : 20,
    "kela " : 25,
    "grapes" : 12
}

a = list(fruits.values())[0]

print(a)