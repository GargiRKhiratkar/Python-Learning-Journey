'''


Here is the complete, official list of all built-in functions available globally in Python, organized from A to Z.
## A - B

* abs(): Returns the absolute value of a number (e.g., turns -5 into 5).
* aiter(): Returns an asynchronous iterator for an asynchronous iterable.
* all(): Returns True if all elements in an iterable are true.
* anext(): Returns the next item from an asynchronous iterator.
* any(): Returns True if any element in an iterable is true.
* ascii(): Returns a readable string version of an object, escaping non-ASCII characters.
* bin(): Converts an integer number to a binary string (prefixed with 0b).
* bool(): Converts a value to a Boolean value (True or False).
* breakpoint(): Drops you into the Python debugger to inspect code while it runs.
* bytearray(): Returns a new array of bytes that can be modified (mutable).
* bytes(): Returns a new array of bytes that cannot be modified (immutable). [1, 2, 3, 4, 5]

## C - E

* callable(): Returns True if the object can be called (like a function).
* chr(): Returns the string character representing a specific integer Unicode code point.
* classmethod(): Converts a regular function into a class method inside a class.
* compile(): Compiles source code text into a Python code object.
* complex(): Creates a complex number (e.g., real + imag*j).
* delattr(): Deletes a named attribute from an object.
* dict(): Creates a new dictionary collection.
* dir(): Returns a list of all valid attributes and methods belonging to an object.
* divmod(): Takes two numbers and returns their quotient and remainder as a pair.
* enumerate(): Returns an enumerate object, adding a counter/index to a loop list.
* eval(): Parses and evaluates a string expression as live Python code.
* exec(): Dynamic execution of Python code blocks stored in strings. [6, 7, 8, 9, 10]

## F - I

* filter(): Filters elements out of an iterable using a true/false testing function.
* float(): Converts a number or text string into a decimal floating-point number.
* format(): Formats a value into a specific visual layout or representation.
* frozenset(): Returns an immutable version of a set collection.
* getattr(): Gets the value of a named attribute from an object.
* globals(): Returns a dictionary representing the current global symbol table.
* hasattr(): Returns True if an object contains a specific named attribute.
* hash(): Returns the integer hash value of an object (used for dictionary keys).
* help(): Invokes Python's built-in interactive help system documentation.
* hex(): Converts an integer number into a lowercase hexadecimal string.
* id(): Returns the unique integer identification memory address of an object.
* input(): Pauses the script to read a line of text entered by the user.
* int(): Converts a number or valid text string into a whole integer number.
* isinstance(): Checks if an object is an instance of a specific class or data type.
* issubclass(): Checks if a class is a subclass of another specific class.
* iter(): Returns an iterator object from a collection layout. [11, 12, 13, 14, 15]

## L - O

* len(): Returns the length (number of items) of an object or string collection.
* list(): Creates a new mutable sequence list collection.
* locals(): Updates and returns a dictionary of the current local symbol table.
* map(): Applies a function to all items in an input iterable collection.
* max(): Returns the largest item in an iterable or among arguments.
* memoryview(): Returns a memory view object allowing direct buffer access.
* min(): Returns the smallest item in an iterable or among arguments.
* next(): Retrieves the next item from an active iterator collection.
* object(): Returns a new featureless base object (the root of all classes).
* oct(): Converts an integer number into an octal base string representation.
* open(): Opens a file on your computer and returns an associated file object.
* ord(): Returns the integer Unicode code point representing a single character. [16, 17, 18, 19, 20]

## P - R

* pow(): Returns a base raised to a power (equivalent to base ** exp).
* print(): Prints objects and text strings directly out to the text console window.
* property(): Returns a property attribute used to control class variable access.
* range(): Generates an immutable sequence of numbers, commonly used in for loops.
* repr(): Returns an official, unambiguous string representation of an object.
* reversed(): Returns a reversed iterator over a sequence collection.
* round(): Rounds a floating-point number to a specified number of decimals. [21, 22, 23, 24, 25]

## S - Z

* set(): Creates a new unique collection called a set.
* setattr(): Sets the value of a named attribute on an object.
* slice(): Returns a slice object representing a chunk of index positions.
* sorted(): Returns a brand-new sorted list from the items in any iterable.
* staticmethod(): Transforms a function into a static method inside a class definition.
* str(): Converts any object into a readable text string version.
* sum(): Adds up all the items in an iterable collection together.
* super(): Returns a proxy object that delegates method calls to a parent class.
* tuple(): Creates an immutable sequence collection called a tuple.
* type(): Returns the data type class of an object, or creates a new class type.
* vars(): Returns the __dict__ attribute containing an object's writable variables.
* zip(): Merges multiple iterables together, pairing matching elements side-by-side. [26, 27, 28, 29, 30]

------------------------------
## Keep in Mind:

* Remember that math.factorial() is not on this list because it belongs to the standard library box, meaning it requires import math first.
* All of these names are unprotected, so avoid using any of these words as variable names (like writing list = 5 or sum = 10), otherwise you will shadow them.


'''