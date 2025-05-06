#Write a python function which converts inches to cm.


def i_to_c(inch):
    return inch * 2.54
n = int(input("Enter value in inches : "))
print(f"The value in cm is : {i_to_c(n)}")
