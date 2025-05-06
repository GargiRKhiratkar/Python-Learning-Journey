x = 10
'''PyDev console: starting.
Python 3.13.2 (tags/v3.13.2:4f8bb39, Feb  4 2025, 15:23:48) [MSC v.1942 64 bit (AMD64)] on win32
x = 10
x < 10
False

x < 0 or x > 100
False

2 < x < 20
True

x >= 0 and x <= 100
True

denominator = 0
1/denominator
Traceback (most recent call last):
  File "<input>", line 1, in <module>
ZeroDivisionError: division by zero

1/denominator > 1
Traceback (most recent call last):
  File "<input>", line 1, in <module>
ZeroDivisionError: division by zero

denominator != 0 and 1/denominator > 1
False
denominator != 0 and not 1/denominator > 1
False

from operator import truediv
raining = True
raining == True
True

raining is True
True

raining is False
False

raining is not False
True

1 is 1
<input>:1: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
<input>:1: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
True

'a' == 'a'
True

'a b c' == 'a b c'
True

'a b c' is 'a b c'
<input>:1: SyntaxWarning: "is" with 'str' literal. Did you mean "=="?
<input>:1: SyntaxWarning: "is" with 'str' literal. Did you mean "=="?
True

1 +== True
  File "<input>", line 1
    1 +== True
      ^^
SyntaxError: invalid syntax

1 == True
True

1 is True
<input>:1: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
<input>:1: SyntaxWarning: "is" with 'int' literal. Did you mean "=="?
False
from networkx.classes import non_edges

raining is None
'i' in 'team'
False

'i' in 'win'
True

'123'.isnumeric()
True

'12.3'.isnumeric()
False

isinstance(1, int)
True

isinstance(1, float)
False

isinstance(1,(int, float))
True'''



'''LOGICAL OPERATORS 

A         |    B       |     A AND B     |      A OR B       |    NOT A
--------------------------------------------------------------------
FALSE     |  TRUE      |    FALSE        |     FALSE         |   TRUE
FALSE     |  TRUE      |    FALSE        |     TRUE          |   TRUE
TRUE      |  FALSE     |    FALSE        |     TRUE          |   FALSE
TRUE      |  FALSE     |    TRUE         |     TRUE          |   FALSE

'''