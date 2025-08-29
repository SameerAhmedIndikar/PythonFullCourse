# 2_re_module.py
# Demonstration of Python re module functions: match(), search(), findall(), sub(), split()

import re

text = "The rain in Spain falls mainly in the plain."

def demo_match():
    # match() checks for a match only at the beginning of the string
    print("match() demo:")
    result = re.match("The", text)
    if result:
        print("Match found:", result.group())
    else:
        print("No match")

def demo_search():
    # search() searches for the first location where the pattern matches
    print("search() demo:")
    result = re.search("Spain", text)
    if result:
        print("Search found:", result.group())
    else:
        print("Not found")

def demo_findall():
    # findall() returns all non-overlapping matches of pattern in string
    print("findall() demo:")
    result = re.findall(r"\b\w{4}\b", text)  # words with exactly 4 letters
    print("Words with exactly 4 letters:", result)

def demo_sub():
    # sub() replaces occurrences of pattern with a replacement string
    print("sub() demo:")
    result = re.sub("Spain", "France", text)
    print("After substitution:", result)

def demo_split():
    # split() splits the string by the occurrences of the pattern
    print("split() demo:")
    result = re.split(r"\s", text)
    print("Split by whitespace:", result)

if __name__ == "__main__":
    demo_match()
    print()
    demo_search()
    print()
    demo_findall()
    print()
    demo_sub()
    print()
    demo_split()
