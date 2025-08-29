"""
10_Context_Managers.py

Using context managers to handle resources and exceptions.
"""

print("Context manager example")

class ManagedFile:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.file = open(self.filename, 'r')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            print(f"Exception caught in __exit__: {exc_val}")
        self.file.close()
        # Returning False will propagate the exception, True will suppress it
        return False

try:
    with ManagedFile('testfile.txt') as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("File not found.")

print("Program continues after context manager.")
