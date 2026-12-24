# Day 6: Python String Operations

# 1. Store your name
name = "Siya"
print("Name:", name)

# 2. Print the length
print("Length:", len(name))

# 3. Convert to uppercase and lowercase
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())

# 4. Print first and last character
print("First chracter:", name[0])
print("Last chracter:", name[-1])

# 5. Reverse a string
word = "Python"
reversed_word = word[::-1]
print("Original Word:", word)
print("Reversed String:", reversed_word)

# 6. Replace a word in a sentence
sentence = "I'am learning Java."
new_sentence = sentence.replace("Java", "Python")
print("Original sentence:", sentence)
print("Updated sentence:", new_sentence)

# 7. Count a particular character
text = "programming"
count = text.count("m")
print("Number of m:", count)

# ex1
just_sentence = "Have a Nice Day!"
just_words = just_sentence.split()
print("No. of words:", just_words)
print("Length:", len(just_sentence))

# ex2
trial_string = "   HELLO PYTHON   "
removal_space = trial_string.strip()
print("Lowercase String:", removal_space.lower())

another_string = "banana"
print("Find position of n:", another_string.find("n"))

# Problem-Solving with Strings (VERY IMPORTANT PROBLEMS)
# 1. Reverse a String
words = "Automation"

reversed_words = words[::-1]

print("Original Word:", words)
print("Reversed Word:", reversed_words)

# 2. Count Vowels in a String
vowel_word = "Education"
count = 0

vowel_word = vowel_word.lower()

for ch in vowel_word:
    if ch in "aeiou":
        count += 1

print("No.of vowels:", count)

# 3. Check Whether a String Is a Palindrome
aword = "level"
reversed_aword = aword[::-1]

if aword == reversed_aword:
    print("It is a Palindrome!")
else:
    print("Not a palindrome.")
