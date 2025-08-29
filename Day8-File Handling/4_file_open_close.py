"""
4_file_open_close.py

This file demonstrates how to open and close files in Python using the open() function and the close() method.
"""

def open_close_file():
    # Open a file named "example.txt" in write mode ("w").
    # If the file does not exist, it will be created.
    # If the file exists, its contents will be truncated (erased).
    file = open("example.txt", "w")
    
    # Write a string to the file.
    file.write("This is a sample text.")
    
    # Close the file to free up system resources and ensure data is written to disk.
    file.close()

if __name__ == "__main__":
    # Call the open_close_file function to perform the file operations.
    open_close_file()
