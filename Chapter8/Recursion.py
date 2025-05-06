#RECURSION

#Recursion is a function that calls itself again and again!
#It is used to directly use a mathematical formula as a function.

#EXAMPLE:


def factorial(n):
    if n ==1 or n == 0: #BASE CONDITION WHICH DOESN;T CALL THE FUNCTION
        return 1
    else:
        return n*factorial(n-1)

i = int(input("enter a number : "))
print(f"Factorial of {i} is : ", factorial(i))


