#TYPES OF FUNCTIONS
#There are two types of functions
#(1) Built-in functions(Already present in Python)
#(2) User defined functions(Defined by the user)

#examples of builtin-functions include len(), print(), range(), etc.
#the func1() function we defined in our previous example is an example of user defined function




#FUNCTIONS WITH ARGUMENTS
#A function can accept some value and it can work with it. We can put these values in the parantheses.
#A function also return value as shown below:

# def greet(name):
#     gr = "Hello" + name
#     return gr
# a = greet("Harry")
# a will now contain Harry

def GoodDay(name, ending):
    print(f"Have a Good day {name}!")
    print(ending)
GoodDay("Smith", "Thank you")
GoodDay("Divya", "Thanks")