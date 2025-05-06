#Question - Write a python program to print the contents of a directory using the OS module. Search online for the function which does that.

import os

# Specify the directory path (or use the current directory)
directory_path = "/"

# Get the list of files and directories
contents = os.listdir(directory_path)

# Print the contents
print("Contents of the directory:", directory_path)
for item in contents:
    print(item)


#Above code will print the list of files & folders present in C drive