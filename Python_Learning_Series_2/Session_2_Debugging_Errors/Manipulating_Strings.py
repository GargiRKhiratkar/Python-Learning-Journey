'''
STRING METHODS:String Methods are like functions that act on string objects.
In Python, string methods are functions attached to string objects. '''

#STRING
#String ia a datatype in Python
#String is a sequence of characters enclosed in quotes.
#We can primarily write a string in these three ways:
   #a = 'welcome'
   #b = "welcome"
   #c = '''welcome'''

new_str1 = "Niharika"
print(len(new_str1))
print(new_str1[::-1])


#String slicing
#A String in Python can be sliced for getting a part of the strings.
#Consider the following string:
   # name = " S      W      E      T      Y  " => Length = 5
            # 0      1      2      3      4
            # (-5)  (-4)   (-3)   (-2)   (-1)




name = "Sweety"
print(name[1:])
print(name[:5])
print(name[-6:-1])




import string

#strip() is a Python string method used to remove unwanted spaces or characters from the beginning & end of a string.
'''
An f-string (formatted string) is a modern way to insert variables or expressions inside a string in Python.

You write f before the string and place variables inside {}.
'''
Name = input("Enter your name:  ").strip().title()
print(f"Hello, {Name}")


str1 = " Himani  i      "
print(str1.strip())



'''When .split() is used, Python internally:

Scans the string character by character
Detects the separator (default is space " ")
Cuts the string wherever separator appears
Stores each piece into a list
Returns that list'''

Thought = input("Enter your thought: ")
print(Thought.split())



# string.capwords() does not make all letters capital.
# It only makes the first letter of each word uppercase.
print(string.capwords("ayesha is a girl"))



