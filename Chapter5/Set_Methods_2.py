#SET METHODS

s ={1,5,32,54,5,5,5,"Sweetie"}
print(s,type(s))

#(1) Add Method
s.add(566)
print(s, type(s))


'''
🔹 Basic Set Methods
Method	Description
add(elem)	Adds a single element to the set.
update(iterable)	Adds multiple elements from an iterable (list, tuple, etc.) to the set.
remove(elem)	Removes an element. Raises KeyError if not found.
discard(elem)	Removes an element. Does nothing if not found (no error).
pop()	Removes and returns a random element.
clear()	Removes all elements from the set.
🔹 Set Operations
Method	Description
union(other_set) or `	`
intersection(other_set) or &	Returns elements common to both sets.
difference(other_set) or -	Returns elements in the first set but not in the second.
symmetric_difference(other_set) or ^	Returns elements in either set but not both.
🔹 Comparison & Checks
Method	Description
issubset(other_set)	Returns True if the set is a subset.
issuperset(other_set)	Returns True if the set is a superset.
isdisjoint(other_set)	Returns True if sets have no elements in common.
✅ Example
python
Copy
Edit
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))             # {1, 2, 3, 4, 5}
print(a.intersection(b))      # {3}
print(a.difference(b))        # {1, 2}
print(a.symmetric_difference(b))  # {1, 2, 4, 5}'''


