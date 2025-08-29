"""
8_file_modes.py

This file explains different file modes used in Python's open() function.
"""

def explain_file_modes():
    # Dictionary mapping file mode characters to their descriptions.
    modes = {
        "r": "Read (default) - Opens a file for reading, error if file does not exist",
        "w": "Write - Opens a file for writing, creates file if not exists, truncates if exists",
        "a": "Append - Opens a file for appending, creates file if not exists",
        "x": "Exclusive creation - Creates a file, returns error if file exists",
        "b": "Binary mode - Used with other modes for binary files",
        "t": "Text mode (default) - Used with other modes for text files",
        "+": "Update mode - Opens a file for updating (reading and writing)"
    }

    # Iterate over the dictionary and print each mode with its description.
    for mode, description in modes.items():
        print(f"{mode}: {description}")

if __name__ == "__main__":
    # Call the explain_file_modes function to display the file modes.
    explain_file_modes()
