"""
6_file_writing.py

This file demonstrates how to write data to files in Python using the open() function.
"""

def write_file():
    # Open the file "output.txt" in write mode ("w") using a context manager.
    # If the file does not exist, it will be created.
    # If the file exists, its contents will be truncated (erased).
    with open("output.txt", "w") as file:
        # Write a single line string to the file.
        file.write("This is a line written to the file.\n")
        
        # Write multiple lines to the file using writelines().
        # The argument is a list of strings, each representing a line.
        file.writelines(["Line 1\n", "Line 2\n", "Line 3\n"])

if __name__ == "__main__":
    # Call the write_file function to perform the file writing operations.
    write_file()
