#SETS

#Set is a collection of non-repetitive elements.

s= set()  # no repetition allowed!
s.add(1)
s.add(2)
print(s) # or set= {1,2}


#Properties of Sets
#(1) Sets are unordered => Element's order doesn't matter.
#(2) Sets are un-indexed => Cannot access elements by index.
#(3) There is no way to change items on sets.
#(4) Sets cannot contain duplicate values.




#Operations on Sets
#len(s) : Returns the length of the set
#s.remove() : Updates the set & removes the specified value from the set
#s.pop() : Removes an arbitrary element from the set & return the element removed.
#s.clear() : empties the set s
#s.union({}) : Returns a new set with all items from both sets.
#s.intersection({}) : Return a set which contains only item in both sets.



d = {}
print(type(d))

s2 ={1,5,32,54,5,5,5} #prints duplicate values only once!
print(s2)


e = set() #To make an empty set
#Don't use s = {} as it will create an empty dictionary

