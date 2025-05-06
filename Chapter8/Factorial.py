''' factorial(1) =  1
    factorial(2) =  2*1
    factorial(3) =  3*2*1
    factorial(4) =  4*3*2*1
    factorial(5) =  5*4*3*2*1

factorial = n*factorial(n-1) '''




'''def factorial(n):
    if(n == 1 or n == 0):
        return 1
    return n*factorial(n-1)

n = int(input("Enter a number : "))
print(f"Factorial of a number is : {factorial(n)}")'''


#The programmer needs to be very careful while working with recursion ensure that the function doesn't infinitely keep calling itself.
#Recursion is sometimes the most direct way to code an algorithm.


''' 
#BUILT-IN FACTORIAL FUNCTION

import math
n = int(input("Enter a value: "))
result = math.factorial(n)
print("factorial of", n, "is:", result)'''


#Handling negative numbers
import math
try:
    n = int(input("Enter a value: "))
    result = math.factorial(n)
    print("Factorial of", n, "is:", result)
except ValueError:
    print("Please enter a positive number")