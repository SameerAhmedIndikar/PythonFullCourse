"""
7_file_append.py

This file demonstrates how to append data to existing files in Python using the open() function.
"""

def append_file():
    # Open the file "output.txt" in append mode ("a") using a context manager.
    # If the file does not exist, it will be created.
    # Data written in append mode is added to the end of the file without truncating existing content.
    with open("output.txt", "a") as file:
        # Write a new line to the file.
        file.write("This line is appended.\n")

if __name__ == "__main__":
    # Call the append_file function to perform the append operation.
    append_file()
