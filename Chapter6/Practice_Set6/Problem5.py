#Write a program which finds out whether a given name is present in a list or not.


name_list = ['Harry', 'Sweetie', 'Elizabeth', 'Jack', 'Marlin']

name = input("Enter a name : ")
if((name in name_list)):
    print("Name is present in the given list.")
else:
    print("Name is not present in the given list.")