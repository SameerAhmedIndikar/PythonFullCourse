"""
5_file_reading.py

This file demonstrates different ways to read files in Python using the open() function.
"""

def read_file():
    # Open the file "example.txt" in read mode ("r") using a context manager.
    # The context manager automatically closes the file when done.
    with open("example.txt", "r") as file:
        # Read the entire content of the file as a single string.
        content = file.read()
        print("Read entire content:")
        print(content)

    # Open the file again in read mode to read line by line.
    with open("example.txt", "r") as file:
        print("\nRead line by line:")
        # Iterate over the file object to read one line at a time.
        for line in file:
            # Print each line without adding extra newline (end='').
            print(line, end='')

    # Open the file again in read mode to read all lines into a list.
    with open("example.txt", "r") as file:
        # Read all lines and store them as a list of strings.
        lines = file.readlines()
        print("\nRead lines into a list:")
        print(lines)

if __name__ == "__main__":
    # Call the read_file function to demonstrate file reading methods.
    read_file()
