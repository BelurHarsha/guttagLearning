#iterate over string characters
s="abc"
print ("each character seperatly:")
for character in s:
    print(character)

#count vowesl in a word
vowel_count = 0
word = input("Enter a Word: ")
for letter in word:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

print(f"the word '{word}' has {vowel_count} vowels")

#build reverse string
original_string = "hello"
reversed_string = ""

for character in original_string:
    reversed_string = character + reversed_string

print(f"The original word{word} and reversed word {reversed_string}")

#count consants and vowels seperatly
text = input("Enter a sentence: ")
vowel_count = 0
consonant_count = 0
other = 0

for character in (text):
    if character.isalpha():
        if character in "aeiouAEIOU" :
            vowel_count = vowel_count + 1
        else :
            consonant_count = consonant_count+ + 1
    else :
        other = other + 1

print(f"The sentence '{text}' has {vowel_count} vowels, {consonant_count} consonants and {other} other characters")