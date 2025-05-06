#Write a program to greet all the person names stored in list 'l' and which starts with S.
# l=["Harry", "Soham", "sachin", "Rahul"]

l=["Harry", "Soham", "sachin", "Rahul"]

for name in l:
    if(name.startswith("S")):
        print(f"Hello {name}")