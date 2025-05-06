s = [1, 34, 56, "Saina", "Seema", "True",56]
print(s)
no = s.count(56)
print(no)

i = s.index("True")
print(i)

my_tuple = (1,2,3)
repeated = my_tuple * 3
print(repeated)

print(2 in my_tuple)
print(8 in my_tuple)

print(len(s))
print(len(my_tuple))


#Unpacking Tuple
my_tuple2 = (54,39,29,78,17,5)
a,b,c,d,e,f= my_tuple2
print(a,b,c,d,e,f)






'''Tuple Methods in Python
count(x) → Returns the number of times x appears in the tuple.

index(x, [start, end]) → Returns the index of the first occurrence of x. Raises an error if x is not found.

Example Usage
python
Copy
Edit
t = (10, 20, 30, 20, 40)

print(t.count(20))  # Output: 2
print(t.index(30))  # Output: 2
Other Useful Functions for Tuples
Even though tuples have limited methods, you can use built-in Python functions with them:

len(tuple) → Returns the number of elements in the tuple.

max(tuple) → Returns the largest element.

min(tuple) → Returns the smallest element.

sum(tuple) → Returns the sum of all numerical elements.

sorted(tuple) → Returns a sorted list of tuple elements (does not modify the tuple).

Example
python
Copy
Edit
t = (5, 2, 8, 1)

print(len(t))      # Output: 4
print(max(t))      # Output: 8
print(min(t))      # Output: 1
print(sum(t))      # Output: 16
print(sorted(t))   # Output: [1, 2, 5, 8]  (returns a list)
Since tuples are immutable, if you need to modify them (e.g., add or remove elements), you must first convert them to a list.'''