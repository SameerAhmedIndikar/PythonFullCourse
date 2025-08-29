"""
9_file_handling_exceptions.py

This file demonstrates how to handle exceptions that may occur during file operations in Python.
"""

def file_handling_with_exceptions():
    try:
        # Attempt to open a file that does not exist to trigger an exception.
        with open("non_existent_file.txt", "r") as file:
            # Read the content of the file if it exists.
            content = file.read()
            print(content)
    except FileNotFoundError:
        # Handle the case where the file is not found.
        print("Error: The file does not exist.")
    except IOError:
        # Handle other input/output errors.
        print("Error: An I/O error occurred.")
    else:
        # This block executes if no exceptions were raised in the try block.
        print("File read successfully.")
    finally:
        # This block always executes, regardless of exceptions.
        print("Execution completed.")

if __name__ == "__main__":
    # Call the function to demonstrate exception handling during file operations.
    file_handling_with_exceptions()
