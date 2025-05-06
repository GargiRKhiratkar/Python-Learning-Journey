#If the languages of two friends are same; what will happen to the program in problem 6?

dict = {}
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})
lang = input("Enter favorite langauge : ")
fname = input("Enter name of your friend : ")
dict.update({fname:lang})

print(dict)

#2 keys are SAME: Latest value will be considered
# 2 values are same: 2 values can be same