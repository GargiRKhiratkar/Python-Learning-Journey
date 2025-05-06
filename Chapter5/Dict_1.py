#DICTIONARY

#defintion : Dictionary is a collection of key-value pairs.

#Syntax :
'''a = {"key":"value",
"harry":"code",
"marks":"100",
"list":"[1,2,9]"
}'''

#  a[key]      => Prints "value"
#  a[list]     => Prints[1,2,9]


#properties of Python Dictionaries
# (1) It is Unordered.
# (2) It is Mutable.
# (3) It is indexed.
# (4) Cannot contain duplicate keys.



marks = {
    "Sweetie": 98,
    "Marlin": 89,
    "Amritaa": 88
}

print(marks,"\n", type(marks))
print(marks["Sweetie"])

#we can use list of list but if we do we cannot get marks of tge specific student by name.
#marks = [["Sweetie", 98]]