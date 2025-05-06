#Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.

dict = {}
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})

print(dict)