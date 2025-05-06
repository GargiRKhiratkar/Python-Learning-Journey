#Write a program using functions to find the greatest of three numbers.

# def great_num():
#     a = int(input("Enter a number : "))
#     b = int(input("Enter a number : "))
#     c = int(input("Enter a number : "))
#     if(a>b and a>c):
#         print("a is the greatest!")
#     elif (b > a and b > c):
#         print("b is the greatest!")
#     elif (c > a and c > b):
#         print("c is the greatest!")
#
# great_num()


def greatest(a,b,c):
    if(a>b and a>c):
        return a
    elif(b>a and b>c):
        return b
    elif(c>a and c>b):
        return c
a=1
b=0
c=8

print(greatest(a,b,c))