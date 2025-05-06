a = int(input("Enter your age : "))


#IF-ELIF-ELSE LADDER
#If else and elif statements are a multiway decision taken by our program due to certain conditions in our code.



if(a>=18):
    print("You are above the age of consent.")
    print("Good for you!")
elif(a<0):
    print("you are entering an invalid negative age, please enter a valid age.")
elif (a == 0):
    print("you are entering 0, please enter a valid age.")
else:
    print("You are below the age of consent.")


print("End of program!!")