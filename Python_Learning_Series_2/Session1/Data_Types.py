#Python is a dynamically typed language
x: int
x = 1
x = 'abc'
print(x)



abc = 1
print(isinstance(abc, int))



#HERON'S FORMULA
#Taking integer value as an input
import math
a = int(input("Enter the length of side a: "))
b = int(input("Enter the length of side b: "))
c = int(input("Enter the length of side c: "))
s = (a+b+c)/2
area = math.sqrt((s*(s-a)*(s-b)*(s-c)))
print(area)

