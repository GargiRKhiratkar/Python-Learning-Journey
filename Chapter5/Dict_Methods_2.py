
#Dictionary Methods
#a.items()                 => Returns a list or (key,value) tuples.

marks = {
    "Sweetie": 98,
    "Marlin": 89,
    "Amritaa": 88,
    89: "Jiya"
    }

print(marks.items())



#a.keys()                  => Returns a list containing dictionary's keys.

print(marks.keys())

print(marks.values())






#a.update({"friends":})    => Updates the dictionary with supplied key-value pairs

marks.update({"Sweetie": 99, "Renuka":100})
print(marks)





#a.get("name")             => Returns the value of the specified keys(and values is returned e.g., "harry" is returned here).

print(marks.get("Marlin2")) #Prints None
print(marks["Marlin"])      #Returns an error





'''Access & Retrieval
dict.get(key, default=None) – Returns the value for key if it exists, else returns default.

dict.keys() – Returns a view of all keys.

dict.values() – Returns a view of all values.

dict.items() – Returns a view of all key-value pairs.

🆕 Adding & Updating
dict.update(other_dict) – Updates the dictionary with key-value pairs from another dictionary.

dict.setdefault(key, default=None) – Returns value if key exists; if not, inserts key with default value.

❌ Removing
dict.pop(key, default=None) – Removes the key and returns its value; if key is not found, returns default.

dict.popitem() – Removes and returns the last inserted key-value pair (LIFO order since Python 3.7).

dict.clear() – Removes all items from the dictionary.

🧪 Checking
key in dict – Returns True if the key exists.

len(dict) – Returns the number of key-value pairs.'''


#MUST TRY:
# dict.pop(key[, default])
# dict.popitem()