#Write a program using function to convert celsius to fahrenheit.
'''FORMULA =>  C/5 = (F-32)/9'''
#C = 5*(F-32)/9

def f_to_c(f):
    return 5 * (f - 32) / 9
f = int(input("Enter the temperature in F : "))
c = f_to_c(f)
print(f"{round(c,2)} °C")