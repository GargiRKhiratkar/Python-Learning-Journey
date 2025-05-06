friends = ["Sweety", "Mona", "Rose", "Adam", "89", "false", "345.6"]
print(friends)

friends.append("Eve")
print(friends)

l1 = [1, 23, 43, 34,35, 667, 75, 80, 459, 1450]
l1.sort()
print(l1)

l2 = [23, 43, 34,35, 667, 75]
l2.reverse()
print(l2)

l3 = [ 667, 75, 80, 459, 1450]
l3.insert(2, 367) #Inserting 367 at index 2
print(l3)

l4 = ["Rosie", "Sweetie", "Jennie", "Ariana"]
print(l4.pop(2))
print(l4)

l5 = ["abc", "xyz", "qwerty", "lmo"]
print(l5.pop(1)) #Returns the value being popped!
l5.remove("lmo")
print(l5)



'''1. Adding Elements
append(x) → Adds an item x to the end of the list.

extend(iterable) → Extends the list by appending elements from an iterable (list, tuple, etc.).

insert(index, x) → Inserts an item x at a given position.

2. Removing Elements
remove(x) → Removes the first occurrence of x from the list.

pop([index]) → Removes and returns the item at the given index (default is the last item).

clear() → Removes all elements from the list.

3. Searching and Counting
index(x, [start, end]) → Returns the index of the first occurrence of x.

count(x) → Returns the number of occurrences of x in the list.

4. Sorting and Reversing
sort(key=None, reverse=False) → Sorts the list in ascending order (or descending if reverse=True).

reverse() → Reverses the elements of the list in place.

5. Copying
copy() → Returns a shallow copy of the list.

6. Other Useful Methods
len(list) → Returns the number of elements in the list.

max(list) → Returns the largest element.

min(list) → Returns the smallest element.

sum(list) → Returns the sum of all elements (for numerical lists).'''