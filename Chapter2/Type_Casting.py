# There may be times when you want to specify a type on to a variable. This can be done with casting. Python is an object-orientated language, and as such it uses classes to define data types, including its primitive types.

# Casting in python is therefore done using constructor functions:

# int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)
# float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
# str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals

v = 90.98
print(type(v))


ty = 90
print(type(ty))

greet = "Good Morning! Have a great day!"
print(type(greet))

a = "23.78"
b = float(a) #z but the type should be float
t = type(b)
print(t)