# 1. Write a Python program to calculate the length of a string.
# from selectors import SelectSelector
import string
from unittest import result

a = "google.com"
print(len(a))
# 2. Write a Python program to count the number of characters (character frequency) in a string.
# Sample String : google.com'
# Expected Result : {'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
text = "google.com"
result = {}
for ch in text:
      if ch in result:
          result[ch] = result[ch] + 1
      else:
         result[ch] = 1
print(result)
# 3. Write a Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
def string_both_ends(string):
    if len(string) < 2:
        return ''
    return string[0:2] + string[-2:]
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
print(string_both_ends("w3resource"))
# Sample String : 'w3'
# Expected Result : 'w3w3'
print(string_both_ends("w3"))
# Sample String : ' w'
# Expected Result : Empty String
print(string_both_ends("w"))
# 4. Write a Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'
def change_char(str1):
    char = str1[0]
    str1 = str1.replace(char, "$")
    str1 = char + str1[1:]
    return str1
print(change_char('restart'))
# 5. Write a Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
# Sample String : 'abc', 'xyz'
# Expected Result : 'xyc abz'
def trao_doi(a,b):
    A = b[:2] + a[2:]
    B = a[:2] + b[2:]
    return A + ' ' + B
print(trao_doi("abc","xyz"))
# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
def them_string(string):
    length = len(string)
    if length < 2:
        if string[-3:] == 'ing':
            string +=('ly')
        else:
            string += ('ing')
    return string
# Sample String : 'abc'
# Expected Result : 'abcing'
print(them_string("abc"))
# Sample String : 'string'
# Expected Result : 'stringly'
print(them_string("string"))
# 7. Write a Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
def not_poor(text):
    chu_not = text.find('not')
    chu_poor = text.find('poor')
    if chu_not != -1 and chu_poor != -1 and chu_not < chu_poor:
        text = text[:chu_not] + 'good' + text[chu_poor + 4:]
    return text
# Sample String : 'The lyrics is not that poor!'
# 'The lyrics is poor!'
print(not_poor("The lyrics is not that poor!"))
print(not_poor("The lyrics is poor!"))
# Expected Result : 'The lyrics is good!'
# 'The lyrics is poor!'
# 8. Write a Python function that takes a list of words and return the longest word and the length
# of the longest one.
# Sample Output:
# Longest word: Exercises
# Length of the longest word: 9
def longest_words(words_list):
    word_len = []
    for n in words_list:
        word_len.append((len(n),n))
    word_len.sort()
    return word_len[-1][0], word_len[-1][1]
result = longest_words(['abc','Exercises','abc'])
print("\nLongest words is: ",result[1])
print("Longest words length: ",result[0])
# 9. Write a Python program to remove the nth index character from a nonempty string.10. Write a Python program to change a given string to a newly string where the first and last
# chars have been exchanged.?
def remove_char(string,n):
    first = string[:n]
    last = string[n+1:]
    return first + last
print(remove_char('Python',3))
# 10. Write a Python program to change a given string to a newly string where the first and last
# chars have been exchanged.
def exchange_string(string):
    return string[-1:] + string[1:-1] + string[:1]
print(exchange_string("Python"))
# 11. Write a Python program to remove characters that have odd index values in a given string.
def odd_values_string(string):
    result = ""
    for i in range(len(string)):
        if i % 2 == 0:
            result += string[i]
    return result
print(odd_values_string("Python"))
# 12. Write a Python program to count the occurrences of each word in a given sentence.
def word_count(string):
    counts = dict()
    words = string.split()
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts
print(word_count("I can do it"))
# 13. Write a Python script that takes input from the user and displays that input back in upper
# and lower cases.
text = (input("Enter your name"))
print(text.upper())
print(text.lower())
# 14. Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
# Sample Words : red, white, black, red, green, black
# Expected Result : black, green, red, white,red
s = "red, white, black, red, green, black"
words = [w.strip() for w in s.split(",")]
unique_words = sorted(set(words))
print(",".join(unique_words))
# 15. Write a Python function to create an HTML string with tags around the word(s).
# Sample function and result :
# add_tags('i', 'Python') -> '<i>Python</i>'
# add_tags('b', 'Python Tutorial') -> '<b>Python Tutorial </b>'
def add_tags(tag, text):
    return f"<{tag}>{text}</{tag}>"

# Examples
print(add_tags('i', 'Python'))                 # '<i>Python</i>'
print(add_tags('b', 'Python Tutorial'))        # '<b>Python Tutorial</b>'

# 16. Write a Python function to insert a string in the middle of a string.
# Sample function and result :
# insert_sting_middle('[[]]<<>>', ' Python') -> [[Python]]insert_sting_middle('{{}}', 'PHP') -> {{PHP}}
def insert_string_middle(container, word):
    mid = len(container) // 2
    return container[:mid] + word + container[mid:]

# Examples
print(insert_string_middle('[[]]', 'Python'))   # [[Python]]
print(insert_string_middle('{{}}', 'PHP'))      # {{PHP}}

# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
# Sample function and result :
# insert_end('Python') -> onononon
# insert_end('Exercises') -> eseseses
def copies_of_last_2_chars(string):
    if len(string) > 1:
        return string[-2:]*4
print(copies_of_last_2_chars("python"))
print(copies_of_last_2_chars("Exercises"))
# 18. Write a Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
# Sample function and result :
# first_three('ipy') -> ipy
# first_three(' python') -> pyt
def first_three(string):
    if len(string) > 2:
        return string[:3]
    else:
        return string
print(first_three("Python"))
print(first_three("ipy"))
# 19. Write a Python program to get the last part of a string before a specified character.
# https://www.w3resource.com/python-exercises
# https://www.w3resource.com/python
string = 'https://www.w3resource.com/python-exercises'
print(string.rsplit('-',1)[0])
# 20. Write a Python function to reverse a string if its length is a multiple of 4.
def reverse_string(string):
    if len(string) % 4 ==0:
        return string[::-1]
    else:
        return string
print(reverse_string("ho ho ho"))
# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2
# uppercase characters in the first 4 characters.
def upper_char(string):
    num_upper = 0
    for letter in string[:4]:
        if letter.upper() == letter:
            num_upper += 1
    if num_upper >= 2:
        return string.upper()
    return string
print(upper_char("Isabelle"))
print(upper_char("IsaBelle"))
# 22.Write a Python program to sort a string lexicographically.
def sort_string(s):
    return "".join(sorted(s))
print(sort_string("python"))
print(sort_string("w3resource"))
# 23. Write a Python program to remove a newline in Python.
text = "Hello World!\nWelcome to Python.\nHave fun coding!\n"

text = text.replace("\n", "")
print(text)
# 24. Write a Python program to check whether a string starts with specified characters.
text = "Python programming is fun"

if text.startswith("Python"):
    print("Yes, the string starts with 'Python'")
else:
    print("No, the string does not start with 'Python'")
# 25. Write a Python program to create a Caesar encryption.
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)

# 26. Write a Python program to display formatted text (width=50) as output.
import textwrap

text = "Python is a powerful programming language that lets you work quickly and integrate systems more effectively."

print(textwrap.fill(text, width=50))

# 27. Write a Python program to remove existing indentation from all of the lines in a given text.
import textwrap

text = """
        Python is powerful,
            yet easy to learn.
    It is widely used in many fields.
"""

print(textwrap.dedent(text))

# 28. Add prefix to all lines
text = """Python is fun.
It is easy to learn.
Indentation matters in Python."""

prefixed_text = "\n".join([">>> " + line for line in text.splitlines()])
print(prefixed_text)

# 29. Set indentation of the first line
text2 = "Python is fun. It is easy to learn. Indentation matters in Python."
indented_text = "    " + text2
print(indented_text)

# 30. Write a Python program to print the following numbers up to 2 decimal places.
numbers = [3.14159, 2.71828, 1.41421, 9.80665]

for num in numbers:
    print(f"{num:.2f}")

# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
numbers = [3.14159, -2.71828, 1.41421, -9.80665]

for num in numbers:
    print(f"{num:+.2f}")

# 32. Write a Python program to print the following positive and negative numbers with no
# decimal places.
numbers = [3.14159, -2.71828, 1.41421, -9.80665]

for num in numbers:
    print(f"{num:+.0f}")

# 33. Write a Python program to print the following integers with zeros to the left of the specified
# width.
numbers = [12, 45, 123, 7]

for num in numbers:
    print(f"{num:05d}")

# 34. Write a Python program to print the following integers with '*' to the right of the specified
# width.
numbers = [12, 45, 123, 7]

for num in numbers:
    print(f"{num:*<5d}")

# 35. Write a Python program to display a number with a comma separator.
number = 1234567890

print(f"{number:,}")

# 36. Write a Python program to format a number with a percentage.
num = 0.756
print(f"{num:.2%}")
# 37. Write a Python program to display a number in left, right, and center aligned with a width of
num = 123
print(f"{num:<10}")   # căn trái
print(f"{num:>10}")   # căn phải
print(f"{num:^10}")   # căn giữa
# 38. Write a Python program to count occurrences of a substring in a string.
text = "Trái cam ngọt hơn trái táo, nhưng trái xoài cũng rất ngon"
print("Số lần xuất hiện từ 'trái':", text.count("trái"))
# 39. Write a Python program to reverse a string.
text = "Python"
print(text[::-1])
# 40. Write a Python program to reverse words in a string.
text = "Python is fun"
print(" ".join(text.split()[::-1]))
# 41. Write a Python program to strip a set of characters from a string.
def strip_chars(string, chars):
    return "".join(c for c in string if c not in chars)
print()
print("Original string:")
print("I can do it")
print("After stripping a, e, i, o, u")
print(strip_chars("I can do it","aeiou"))
print()
# 42. Write a Python program to count repeated characters in a string.
# Sample string: 'thequickbrownfoxjumpsoverthelazydog'
# Expected output :
# o 4
# e 3
# u 2
# h 2
# r 2
# t 2
import collections
string = 'thequickbrownfoxjumpsoverthelazydog'
d = collections.defaultdict(int)
for char in string:
    d[char] += 1
for char in sorted(d,key=d.get, reverse=True):
    if d[char] > 1:
        print('%s %d' % (char, d[char]))
# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
# Sample output:
# The area of the rectangle is 1256.66cm2
# The volume of the cylinder is 1254.725cm3
area = 1256.66
volume = 1254.725
decimals = 2
print("The area of the rectangle is {0:.{1}f}cm\u00b2".format(area, decimals))
decimals = 3
print("The volume of the cylinder is {0:.{1}f}cm\u00b3".format(volume, decimals))
# 44. Write a Python program to print the index of a character in a string.
# Sample string: w3resource
# Expected output:
# Current character w position at 0
# Current character 3 position at 1
# Current character r position at 2
# - - - - - - - - - - - - - - - - - - - - - - - - -
# Current character c position at 8
# Current character e position at 9
string = "w3resource"
for index, char in enumerate(string):
    print("current character", char, "position at", index)
# 45. Write a Python program to check whether a string contains all letters of the alphabet.
import string
alphabet = set(string.ascii_letters)
input_string = 'The quick brow fox jump over the lazy dog'
print(set(input_string.lower()) >= alphabet)
input_string = 'The quick brow fox jump over the lazy cat'
print(set(input_string.lower()) >= alphabet)
# 46. Convert string into list of words
text = "The quick brown fox jumps over the lazy dog."
words = text.split()
print(words)

# 47. Lowercase the first n characters in a string
string = "PYTHONPROGRAMMING"
n = 6
result = string[:n].lower() + string[n:]
print(result)

# 48. Swap commas and dots in a string
sample = "32.054,23"
swapped = sample.replace('.', 'TEMP').replace(',', '.').replace('TEMP', ',')
print(swapped)

# 49. Count and display vowels in text
text = "Python programming is fun"
vowels = "aeiouAEIOU"
found = [ch for ch in text if ch in vowels]
print("Vowels:", found)
print("Count:", len(found))

# 50. Split a string on the last occurrence of the delimiter
string = "one-two-three-four"
parts = string.rsplit('-', 1)
print(parts)



