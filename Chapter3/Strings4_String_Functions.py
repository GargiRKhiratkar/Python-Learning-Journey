# STRING FUNCTIONS
# Some of the mostly used functions to perform operations on or manipulate strings are:
# (1) len()function :- This unction returns the length of the strings

name = "sweety"
print(len(name))

print(name.endswith("ety"))
print(name.endswith("etye"))

print(name.startswith("swe"))
print(name.startswith("Swe"))
#Startswith() function is case sensitive

print(name.capitalize())
#name.capitalize() function  capitalizes only the starting letter of string(not the entire string)


msg = "hello world!!"
capitalized_string = msg.capitalize()
print(capitalized_string)


replaced_string = msg.replace("world","Python")
print(replaced_string)

msg_1 = "Hello Sia"
index = msg_1.find("Sia")
print(index)


sentence = "He is a boy"
# [start : end : step]
print(sentence[1:8:3])


'''Here are some of the most commonly used string functions in Python:

### 1. **String Manipulation**
- `str.lower()` – Converts a string to lowercase.
- `str.upper()` – Converts a string to uppercase.
- `str.title()` – Converts the first character of each word to uppercase.
- `str.capitalize()` – Capitalizes the first character of the string.
- `str.strip()` – Removes leading and trailing whitespace.
- `str.lstrip()` – Removes leading whitespace.
- `str.rstrip()` – Removes trailing whitespace.
- `str.replace(old, new)` – Replaces occurrences of a substring.
- `str.split(delimiter)` – Splits a string into a list based on a delimiter.
- `str.join(iterable)` – Joins a list of strings into a single string.
- `str.center(width, char)` – Centers the string with a specified width and padding character.

### 2. **Searching & Checking**
- `str.find(substring)` – Returns the index of the first occurrence of a substring, or `-1` if not found.
- `str.index(substring)` – Similar to `find()`, but raises an error if not found.
- `str.startswith(prefix)` – Checks if a string starts with the given prefix.
- `str.endswith(suffix)` – Checks if a string ends with the given suffix.
- `str.count(substring)` – Returns the number of times a substring appears in the string.

### 3. **Validation**
- `str.isalpha()` – Returns `True` if all characters are letters.
- `str.isdigit()` – Returns `True` if all characters are digits.
- `str.isalnum()` – Returns `True` if all characters are alphanumeric.
- `str.isspace()` – Returns `True` if the string consists of only whitespace.
- `str.islower()` – Returns `True` if all characters are lowercase.
- `str.isupper()` – Returns `True` if all characters are uppercase.

### 4. **Formatting**
- `str.format()` – Formats a string using placeholders.
- `f"{variable}"` – F-strings for easy string interpolation (Python 3.6+).
- `str.zfill(width)` – Pads the string with zeros on the left.
- `str.ljust(width, char)` – Left-aligns the string with padding.
- `str.rjust(width, char)` – Right-aligns the string with padding.

Would you like examples for any of these? 🚀'''