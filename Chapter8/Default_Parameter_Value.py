#DEFAULT PARAMETER VALUE
'''We can have a value as default argument in function.'''

#If we specify name="stranger" in the line containing def, this value is used when no argument is passed.

def greet(name,end="Thanks"):
    print(f"GoodDay, {name}!!")
    print(end)
greet("Harry")

