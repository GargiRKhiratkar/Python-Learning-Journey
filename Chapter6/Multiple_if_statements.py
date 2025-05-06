a = int(input("Enter your age : "))


#if statement number1
if(a%2 ==0):
    print("a is even")
#End of if statement number1


#if statement number2
if(a>=18):
    print("You are above the age of consent.")
    print("Good for you!")
elif(a<0):
    print("Enter a valid age.")
else:
    print("You are below the age of consent.")
#End of if statement number2


print("END OF PROGRAM!!")



#IMPORTANT NOTES:
#(1) There can be any number of Elif statements.
#(2) Last else is executed only if all the conditions inside elifs fail.