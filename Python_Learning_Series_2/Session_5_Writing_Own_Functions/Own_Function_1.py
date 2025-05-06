'''A function in Python is a reusable block of code designed to perform a specific,
 single task.
 It only runs when it is "called" or invoked by name, helping you organize code, reduce
repetition (the "DRY" or Don't Repeat Yourself principle), and make programs  more modular'''


'''Ideally, a function should perform a single, specific task. This approach follows a 
foundational programming standard called the Single Responsibility Principle.
While Python physically allows you to write a function that does many unrelated things, 
doing so makes your code messy, hard to test, and difficult to reuse.'''

#def stands for define

def func_1():
    print("called function")
func_1()


'''In Python, an Ellipsis (written as ...) is a built-in constant value.
 It is most commonly used as a clean placeholder for unwritten code,
or as a structural marker in advanced data slicing and type hinting.'''

def func_2():
    ... #This 3 dots are called as Ellipses

func_2()



'''The pass statement in Python is a null operation.
 When it executes, nothing happens.It is used as a syntax placeholder when Python requires
a statement to be present, but you do not want to execute any code yet.'''

def func_3():
    pass
func_3()



'''The round() function in Python is a built-in tool used to round a floating-point number to a
 specified number of decimals.'''
#Syntax:  round(number, ndigits)
'''number: The numeric value you want to round.ndigits (Optional): The number of decimal places 
to round to. If omitted, it defaults to 0 and returns an integer.'''

def add(a, b):
    a = float(a)
    b = float(b)
    return round(a + b, 8)
print(add(1, 2))
print(add(1.2, 2.2))
print(add(11, 20))
print(add('1', '2'))
print(add(10, 20))