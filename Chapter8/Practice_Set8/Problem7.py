#Write a Python function to remove a given word from a list as strip at the same time.

def rem(l, word):
    n = []
    for item in l:
        if not(item==word):
            n.append(item.strip(word))
    return n

l = ["Harry", "Soham", "Shubham", "Rohan", "an"]
print(rem(l,"an"))