#Write a python function to print first n lines of the pattern:
'''
***
**
*
for n = 3
'''

def pattern(n):
    if(n==0):
        return #JAISE HI EETURN DIKHEGA FUNCTION CALL KHATAM HO JAYEGI, FUNCTION WAHI STOP HO JAYEGA!
    #NEECHE WALA CALL NAHI HOGA, RETURN DIKHTE HI RUK JATA HAI!
    print("*" * n)
    pattern(n-1)

pattern(5)

