#Python lists are containers to store a set of values of any data type.
#Example: friend = ["Sweety", "Mona", "Rose", "Adam", "89", "false"]
friends = ["Sweety", "Mona", "Rose", "Adam", "89", "false", "345.6"]
print(friends)

print(friends[0])
print(friends[6])

#Lists are Mutable!!
#Unlike strings lists are mutable .
friends[2] = "Grapes"
print(friends[2])
print(friends[1:4])