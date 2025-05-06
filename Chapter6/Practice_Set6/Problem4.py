#Write a program to find whether a given username contains less than 10 characters or not.


user_name = input("Enter your username : ")
if(len(user_name)<10):
    print("Your username contains Less than 10 characters.")
else:
    print("Your username contains More than or equal to 10 characters.")