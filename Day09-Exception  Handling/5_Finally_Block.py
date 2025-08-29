"""
5_Finally_Block.py

Using finally block.

The finally block always runs, regardless of whether an exception occurred or not.
"""

print("Using finally block")

try:
    f = open("testfile.txt", "r")
    content = f.read()
except FileNotFoundError:
    print("File not found.")
else:
    print("File content read successfully.")
finally:
    print("Executing finally block.")
    try:
        f.close()
    except NameError:
        print("File was never opened.")

print("Program continues after finally block.")
