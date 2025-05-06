#STRING
#String ia a datatype in Python
#String is a sequence of characters enclosed in quotes.
#We can primarily write a string in these three ways:
   #a = 'welcome'
   #b = "welcome"
   #c = '''welcome'''


#String slicing
#A String in Python can be sliced for getting a part of the strings.
#Consider the following string:
   # name = " S      W      E      T      Y  " => Length = 5
            # 0      1      2      3      4
            # (-5)  (-4)   (-3)   (-2)   (-1)

#The index in a string starts from 0 to (length-1) in Python. In order to slice a string we use the following syntax:
#sl = name[ind_start:ind_end]


#Strings are Immutable


name = "Brijmohan"
name_short = name[4:9]
print(name_short)

character1 = name[1]
print(character1)