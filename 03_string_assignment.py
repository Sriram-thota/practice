# STRING DATATYPE ASSIGNMENT - 50 QUESTIONS
# ========================================
import re
# SOLVED EXAMPLE
# --------------
# Question: Count vowels in the string "Hello World"
print("SOLVED EXAMPLE:")
print("Count vowels in the string 'Hello World'")
text = "Hello World"
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)
print(f"String: {text}")
print(f"Number of vowels: {count}")
print("-" * 50)

# ASSIGNMENT QUESTIONS (50 QUESTIONS)
# ==================================

# Question 1: Reverse the string "Python Programming"
print("Question 1: Reverse the string 'Python Programming'")
text = "Python Programming"
reversed_text = text[::-1]   
print(reversed_text)

# Question 2: Check if "racecar" is a palindrome
print("\nQuestion 2: Check if 'racecar' is a palindrome")
text = "racecar"
is_palindrome = text == text[::-1]
print(is_palindrome)

# Question 3: Count the number of words in "Python is a great programming language"
print("\nQuestion 3: Count the number of words in 'Python is a great programming language'")
text = "Python is a great programming language"
word_count = len(text.split())  # split() breaks sentence into words
print(word_count)

# Question 4: Convert "hello world" to title case
print("\nQuestion 4: Convert 'hello world' to title case")
text = "hello world"
title_case = text.title()
print(title_case)

# Question 5: Find the length of string "Data Science"
print("\nQuestion 5: Find the length of string 'Data Science'")
text = "Data Science"
print(len(text))

# Question 6: Replace all spaces with underscores in "Machine Learning"
print("\nQuestion 6: Replace all spaces with underscores in 'Machine Learning'")
text = "Machine Learning"
replaced = text.replace(" ", "_")
print(replaced)

# Question 7: Check if "python" is in "Python Programming Language"
print("\nQuestion 7: Check if 'python' is in 'Python Programming Language'")
text = "Python Programming Language"
print("python" in text.lower())  # case-insensitive check

# Question 8: Extract the first 5 characters from "Artificial Intelligence"
print("\nQuestion 8: Extract the first 5 characters from 'Artificial Intelligence'")
text = "Artificial Intelligence"
print(text[:5])

# Question 9: Convert "UPPERCASE" to lowercase
print("\nQuestion 9: Convert 'UPPERCASE' to lowercase")
text = "UPPERCASE"
print(text.lower())

# Question 10: Remove all vowels from "Computer Science"
print("\nQuestion 10: Remove all vowels from 'Computer Science'")
text = "Computer Science"
vowels = "aeiouAEIOU"
no_vowels = "".join(ch for ch in text if ch not in vowels)
print(no_vowels)

# Question 11: Find the most frequent character in "mississippi"
print("\nQuestion 11: Find the most frequent character in 'mississippi'")
text = "mississippi"
most_frequent = max(set(text), key=text.count)  # set avoids duplicates
print(most_frequent)

# Question 12: Check if two strings are anagrams: "listen" and "silent"
print("\nQuestion 12: Check if two strings are anagrams: 'listen' and 'silent'")
s1, s2 = "listen", "silent"
is_anagram = sorted(s1) == sorted(s2)
print(is_anagram)

# Question 13: Capitalize first letter of each word in "python programming language"
print("\nQuestion 13: Capitalize first letter of each word in 'python programming language'")
text = "python programming language"
print(text.title())

# Question 14: Count consonants in "Hello World"
print("\nQuestion 14: Count consonants in 'Hello World'")
text = "Hello World"
vowels = "aeiouAEIOU"
consonant_count = sum(1 for ch in text if ch.isalpha() and ch not in vowels)
print(consonant_count)

# Question 15: Find the longest word in "Python is a programming language"
print("\nQuestion 15: Find the longest word in 'Python is a programming language'")
text = "Python is a programming language"
words = text.split()
longest = max(words, key=len)
print(longest)

# Question 16: Remove all punctuation from "Hello, World! How are you?"
print("\nQuestion 16: Remove all punctuation from 'Hello, World! How are you?'")


# Question 17: Check if string starts with "Python"
print("\nQuestion 17: Check if string starts with 'Python'")
text = "Python Programming"
print(text.startswith("Python"))

# Question 18: Find the index of first occurrence of 'o' in "Hello World"
print("\nQuestion 18: Find the index of first occurrence of 'o' in 'Hello World'")
text = "Hello World"
print(text.find("o"))  # returns index of first 'o'

# Question 19: Split string "apple,banana,orange" by comma
print("\nQuestion 19: Split string 'apple,banana,orange' by comma")
text = "apple,banana,orange"
print(text.split(","))

# Question 20: Join list ['Python', 'is', 'awesome'] with spaces
print("\nQuestion 20: Join list ['Python', 'is', 'awesome'] with spaces")
words = ['Python', 'is', 'awesome']
print(" ".join(words))

# Question 21: Check if string contains only digits: "12345"
print("\nQuestion 21: Check if string contains only digits: '12345'")
text = "12345"
print(text.isdigit())

# Question 22: Check if string contains only letters: "HelloWorld"
print("\nQuestion 22: Check if string contains only letters: 'HelloWorld'")
text = "HelloWorld"
print(text.isalpha())

# Question 23: Convert "hello world" to "hElLo WoRlD" (alternating case)
print("\nQuestion 23: Convert 'hello world' to 'hElLo WoRlD' (alternating case)")
text = "hello world"
alt_case = "".join(ch.upper() if i % 2 else ch.lower() for i, ch in enumerate(text))
print(alt_case)

# Question 24: Find all positions of 'a' in "banana"
print("\nQuestion 24: Find all positions of 'a' in 'banana'")
text = "banana"
positions = [i for i, ch in enumerate(text) if ch == "a"]
print(positions)

# Question 25: Remove leading and trailing whitespace from "  Hello World  "
print("\nQuestion 25: Remove leading and trailing whitespace from '  Hello World  '")
text = "  Hello World  "
print(text.strip())

# Question 26: Check if string ends with "ing": "programming"
print("\nQuestion 26: Check if string ends with 'ing': 'programming'")
text = "programming"
print(text.endswith("ing"))

# Question 27: Replace first occurrence of 'o' with '0' in "Hello World"
print("\nQuestion 27: Replace first occurrence of 'o' with '0' in 'Hello World'")
text = "Hello World"
print(text.replace("o", "0", 1))

# Question 28: Find the shortest word in "Python is a programming language"
print("\nQuestion 28: Find the shortest word in 'Python is a programming language'")
text = "Python is a programming language"
words = text.split()
shortest = min(words, key=len)
print(shortest)

# Question 29: Count words that start with 'p' in "Python programming is powerful"
print("\nQuestion 29: Count words that start with 'p' in 'Python programming is powerful'")
text = "Python programming is powerful"

# Question 30: Reverse words in "Hello World Python"
print("\nQuestion 30: Reverse words in 'Hello World Python'")
text = "Hello World Python"
reversed_words = " ".join(text.split()[::-1])
print(reversed_words)

# Question 31: Check if string is a valid email format: "user@example.com"
print("\nQuestion 31: Check if string is a valid email format: 'user@example.com'")


# Question 32: Extract domain from "https://www.example.com/path"
print("\nQuestion 32: Extract domain from 'https://www.example.com/path'")

# Question 33: Count lines in multi-line string
print("\nQuestion 33: Count lines in multi-line string")
text = """Python is fun
Machine Learning is powerful
AI is the future"""
print(len(text.splitlines()))

# Question 34: Find common characters between "hello" and "world"
print("\nQuestion 34: Find common characters between 'hello' and 'world'")
s1, s2 = "hello", "world"
common = set(s1) & set(s2)
print("".join(common))

# Question 35: Check if string is a valid phone number: "+1-555-123-4567"
print("\nQuestion 35: Check if string is a valid phone number: '+1-555-123-4567'")


# Question 36: Extract numbers from "abc123def456ghi789"
print("\nQuestion 36: Extract numbers from 'abc123def456ghi789'")


# Question 37: Convert "snake_case" to "camelCase"
print("\nQuestion 37: Convert 'snake_case' to 'camelCase'")
text = "snake_case"
parts = text.split("_")
camel = parts[0] + "".join(word.capitalize() for word in parts[1:])
print(camel)

# Question 38: Check if string is a valid palindrome ignoring case: "A man a plan a canal Panama"
print("\nQuestion 38: Check if string is a valid palindrome ignoring case: 'A man a plan a canal Panama'")
text = "A man a plan a canal Panama"
cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
print(cleaned == cleaned[::-1])

# Question 39: Find the most common word in "the quick brown fox jumps over the lazy dog"
print("\nQuestion 39: Find the most common word in 'the quick brown fox jumps over the lazy dog'")
text = "the quick brown fox jumps over the lazy dog"
words = text.split()
most_common_word = max(set(words), key=words.count)
print(most_common_word)

# Question 40: Generate acronym from "National Aeronautics and Space Administration"
print("\nQuestion 40: Generate acronym from 'National Aeronautics and Space Administration'")
text = "National Aeronautics and Space Administration"
# Question 41: Check if string contains balanced parentheses: "((()))"
print("\nQuestion 41: Check if string contains balanced parentheses: '((()))'")
text = "((()))"
stack = []
balanced = True
for ch in text:
    if ch == "(":
        stack.append(ch)
    elif ch == ")":
        if not stack:
            balanced = False
            break
        stack.pop()
if stack:
    balanced = False
print(balanced)

# Question 42: Convert "hello world" to Morse code
print("\nQuestion 42: Convert 'hello world' to Morse code")
morse_code = {
    "a": ".-", "b": "-...", "c": "-.-.", "d": "-..", "e": ".",
    "f": "..-.", "g": "--.", "h": "....", "i": "..", "j": ".---",
    "k": "-.-", "l": ".-..", "m": "--", "n": "-.", "o": "---",
    "p": ".--.", "q": "--.-", "r": ".-.", "s": "...", "t": "-",
    "u": "..-", "v": "...-", "w": ".--", "x": "-..-", "y": "-.--",
    "z": "--..", " ": "/"
}
text = "hello world"
morse = " ".join(morse_code[ch] for ch in text)
print(morse)

# Question 43: Find the longest common substring between "programming" and "grammar"
print("\nQuestion 43: Find the longest common substring between 'programming' and 'grammar'")


# Question 44: Check if string is a valid URL: "https://www.google.com"
print("\nQuestion 44: Check if string is a valid URL: 'https://www.google.com'")


# Question 45: Extract all words with length > 5 from "Python programming is amazing and powerful"
print("\nQuestion 45: Extract all words with length > 5 from 'Python programming is amazing and powerful'")
text = "Python programming is amazing and powerful"
words = [w for w in text.split() if len(w) > 5]
print(words)

# Question 46: Convert "hello world" to Pig Latin
print("\nQuestion 46: Convert 'hello world' to Pig Latin")
def pig_latin(word):
    vowels = "aeiou"
    if word[0].lower() in vowels:
        return word + "way"
    else:
        return word[1:] + word[0] + "ay"

text = "hello world"
pig = " ".join(pig_latin(w) for w in text.split())
print(pig)

# Question 47: Check if string is a valid IPv4 address: "192.168.1.1"
print("\nQuestion 47: Check if string is a valid IPv4 address: '192.168.1.1'")
ip = "192.168.1.1"
parts = ip.split(".")
valid_ip = len(parts) == 4 and all(p.isdigit() and 0 <= int(p) <= 255 for p in parts)
print(valid_ip)

# Question 48: Find all substrings of "abc"
print("\nQuestion 48: Find all substrings of 'abc'")


# Question 49: Convert "hello world" to ROT13 encoding
print("\nQuestion 49: Convert 'hello world' to ROT13 encoding")
import codecs
text = "hello world"
rot13 = codecs.encode(text, "rot_13")
print(rot13)

# Question 50: Check if string is a valid credit card number: "4532015112830366"
print("\nQuestion 50: Check if string is a valid credit card number: '4532015112830366'")

