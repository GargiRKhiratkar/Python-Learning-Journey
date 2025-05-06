#WE can provide a skip value as a part of our slice like this:
# word = "amazing"
# word[1:6:2] #mzn

#Other advanced slicing techniques:
# word = "amazing"
# word = [:7]   #word [0:7] - 'amazing'


sentence = "He is a boy"
# [start : end : step]
print(sentence[1:8:3])
word = "amazing"
print(word[1:6:2])
# [start : end : step]
print(word[1:6:3])


word = "amazing"
print(word[:7])   #word [0:7] - 'amazing'
print(word[0:])   #word [0:7] - 'amazing'