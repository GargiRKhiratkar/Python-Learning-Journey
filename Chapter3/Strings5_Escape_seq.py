#ESCAPE SEQUENCE CHARACTERS
#Sequence of characters after backslash "\" :- EScape Sequence Characters
#Escape Sequence Characters comprise of more than one character but represent one character used within strings.
#  \n = New Line ,
#  \t = Tab ,
#  \'  \' = Single Quote ,
#  \\= Backslash

a = "She is a good girl \n but \n not a bad girl."
print(a)

b = "He is so \"shy\"."
print(b)

c = 'She is so \'sweet\'.'
print(c)



'''Escape Sequence	Description
\n	Newline (Moves to a new line)
\t	Tab (Inserts a tab space)
\r	Carriage return (Moves cursor to the beginning of the line)
\b	Backspace (Deletes the previous character)
\f	Form feed (Moves to the next page in printing)
\v	Vertical tab
\'	Single quote (') inside a string
\"	Double quote (") inside a string
\\	Backslash (\) itself
\ooo	Octal value (e.g., \141 represents a)
\xhh	Hexadecimal value (e.g., \x61 represents a)'''