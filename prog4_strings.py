# create a string
s="abc"
print (s)

#Access individual characters(indexing starts at 0!)
print(s[0]) # first character
print(s[1]) # second character
print(s[2]) # third character

#slicing - get substring
print(s[0:2]) #from index 0 upto not including 2

#length of string
print(len(s))

#concatenation of strings
print(s+s)

#print
print(s*3)

#more slicing examples
word ="python"
word[0] = "H" #strings are immutable, cannot be changed. You must create a new string
print(word[3:1])
print(word[-1]) #(last character)
print(word[2:]) #from 2rd character to end
print(word[:4]) #from start to 4 not including 4