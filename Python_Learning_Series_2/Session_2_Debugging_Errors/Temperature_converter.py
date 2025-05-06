f = int(input("Enter the temperature in fahrenheit: "))
c = (f - 32)* 5/9
print(f" '{f}' in degree celsius is: '{c}' ")



'''A ValueError in Python happens when:
The type of value is correct, but the actual value is invalid for that operation. 


age = int("hello")
O/P:  ValueError: invalid literal for int()


import math
math.sqrt(-9)
O/P: ValueError: math domain error




Python exceptions are runtime errors that interrupt the normal flow of a program.
Instead of the program exploding into digital confetti, Python lets you catch and handle these situations gracefully.

'''