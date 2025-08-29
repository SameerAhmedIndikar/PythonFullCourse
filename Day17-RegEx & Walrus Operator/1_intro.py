# 1_intro.py
# Introduction to Regular Expressions (RegEx) in Python
# Covers meta-characters, character sets, and quantifiers

import re

def meta_characters_demo():
    text = "The rain in Spain falls mainly in the plain."
    # . (dot) matches any character except newline
    print("Dot (.) matches any character except newline:")
    print(re.findall("S.a.n", text))  # Matches 'Spain'

    # ^ matches the start of the string
    print("^ matches start of string:")
    print(re.findall("^The", text))  # Matches 'The'

    # $ matches the end of the string
    print("$ matches end of string:")
    print(re.findall("plain.$", text))  # Matches 'plain.'

    # \d matches any digit
    print("\\d matches digits:")
    print(re.findall(r"\d", "There are 12 apples and 30 oranges."))  # ['1', '2', '3', '0']

    # \w matches any alphanumeric character (letters, digits, underscore)
    print("\\w matches alphanumeric characters:")
    print(re.findall(r"\w", "Hello, World!_123"))  # ['H', 'e', 'l', 'l', 'o', 'W', 'o', 'r', 'l', 'd', '_', '1', '2', '3']

    # \s matches any whitespace character
    print("\\s matches whitespace characters:")
    print(re.findall(r"\s", "Hello World! How are you?"))  # [' ', ' ', ' ', ' ']

def character_sets_demo():
    text = "cat bat mat rat"
    # [cb] matches either c or b
    print("Character set [cb] matches 'c' or 'b':")
    print(re.findall(r"[cb]at", text))  # ['cat', 'bat']

    # [a-z] matches any lowercase letter
    print("Character set [a-z] matches any lowercase letter:")
    print(re.findall(r"[a-z]at", text))  # ['cat', 'bat', 'mat', 'rat']

    # [^b] matches any character except 'b'
    print("Negated character set [^b] matches any character except 'b':")
    print(re.findall(r"[^b]at", text))  # ['cat', 'mat', 'rat']

def quantifiers_demo():
    text = "aa aaaa aaaaaa aaaab"
    # * matches 0 or more repetitions
    print("* quantifier (0 or more 'a's followed by 'b'):")
    print(re.findall(r"a*b", text))  # ['aaaab']

    # + matches 1 or more repetitions
    print("+ quantifier (1 or more 'a's):")
    print(re.findall(r"a+", text))  # ['aa', 'aaaa', 'aaaaaa', 'aaaa']

    # ? matches 0 or 1 repetition
    print("? quantifier (0 or 1 'a' followed by 'b'):")
    print(re.findall(r"a?b", text))  # ['b']

    # {n} matches exactly n repetitions
    print("{n} quantifier (exactly 3 'a's):")
    print(re.findall(r"a{3}", text))  # ['aaa', 'aaa']

    # {n,m} matches between n and m repetitions
    print("{n,m} quantifier (between 2 and 4 'a's):")
    print(re.findall(r"a{2,4}", text))  # ['aa', 'aaaa', 'aaaa']

if __name__ == "__main__":
    print("Meta-characters Demo:")
    meta_characters_demo()
    print("\nCharacter Sets Demo:")
    character_sets_demo()
    print("\nQuantifiers Demo:")
    quantifiers_demo()
