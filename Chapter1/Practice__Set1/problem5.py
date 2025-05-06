#Question - Label the program written in problem4 with comments

import os
#Select the directory whose content you want to list
directory_path = "/"
#Use the OS module to list the directory content
contents = os.listdir(directory_path)
#print the Contents of the directory
print(contents)
