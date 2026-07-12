languages = {}

name1 = input ("Enter Name: ")
lang1 = input ("Enter Language: ")

name2 = input ("Enter Name: ")
lang2 = input ("Enter Language: ")

name3 = input ("Enter Name: ")
lang3 = input ("Enter Language: ")

name4 = input ("Enter Name: ")
lang4 = input ("Enter Language: ")

languages.update({name1 : lang1})
languages.update({name2 : lang2})
languages.update({name3 : lang3})
languages.update({name4 : lang4})

print (languages)