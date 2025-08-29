"""
10_exercise.py

This file contains 10 problem questions related to File I/O concepts with their answer code.
"""

# 1. Basic Input Usage
def problem_1():
    name = input("Enter your name: ")
    print("Hello, " + name + "!")

# 2. Basic Output Usage
def problem_2():
    print("Hello, World!")
    print("The answer is", 42)

# 3. Formatted Output
def problem_3():
    name = "Alice"
    age = 30
    print(f"My name is {name} and I am {age} years old.")
    print("My name is {} and I am {} years old.".format(name, age))
    print("My name is %s and I am %d years old." % (name, age))

# 4. File Open and Close
def problem_4():
    file = open("example.txt", "w")
    file.write("This is a sample text.")
    file.close()
    print("File written and closed successfully.")

# 5. File Reading
def problem_5():
    with open("example.txt", "r") as file:
        content = file.read()
        print("Read entire content:")
        print(content)

    with open("example.txt", "r") as file:
        print("\nRead line by line:")
        for line in file:
            print(line, end='')

    with open("example.txt", "r") as file:
        lines = file.readlines()
        print("\nRead lines into a list:")
        print(lines)

# 6. File Writing
def problem_6():
    with open("output.txt", "w") as file:
        file.write("This is a line written to the file.\n")
        file.writelines(["Line 1\n", "Line 2\n", "Line 3\n"])
    print("Data written to output.txt")

# 7. File Appending
def problem_7():
    with open("output.txt", "a") as file:
        file.write("This line is appended.\n")
    print("Data appended to output.txt")

# 8. File Modes Explanation
def problem_8():
    modes = {
        "r": "Read (default) - Opens a file for reading, error if file does not exist",
        "w": "Write - Opens a file for writing, creates file if not exists, truncates if exists",
        "a": "Append - Opens a file for appending, creates file if not exists",
        "x": "Exclusive creation - Creates a file, returns error if file exists",
        "b": "Binary mode - Used with other modes for binary files",
        "t": "Text mode (default) - Used with other modes for text files",
        "+": "Update mode - Opens a file for updating (reading and writing)"
    }
    for mode, description in modes.items():
        print(f"{mode}: {description}")

# 9. Exception Handling in File Operations
def problem_9():
    try:
        with open("non_existent_file.txt", "r") as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print("Error: The file does not exist.")
    except IOError:
        print("Error: An I/O error occurred.")
    else:
        print("File read successfully.")
    finally:
        print("Execution completed.")

# 10. Combined Problem: Write, Append, Read with Exception Handling
def problem_10():
    filename = "combined.txt"
    try:
        # Write initial content
        with open(filename, "w") as file:
            file.write("Line 1\nLine 2\n")

        # Append more content
        with open(filename, "a") as file:
            file.write("Line 3\n")

        # Read and display content
        with open(filename, "r") as file:
            print("Contents of combined.txt:")
            for line in file:
                print(line, end='')

    except Exception as e:
        print(f"An error occurred: {e}")
    else:
        print("\nFile operations completed successfully.")
    finally:
        print("End of combined problem.")

if __name__ == "__main__":
    print("File I/O Exercises\n")
    problem_1()
    print("\n---\n")
    problem_2()
    print("\n---\n")
    problem_3()
    print("\n---\n")
    problem_4()
    print("\n---\n")
    problem_5()
    print("\n---\n")
    problem_6()
    print("\n---\n")
    problem_7()
    print("\n---\n")
    problem_8()
    print("\n---\n")
    problem_9()
    print("\n---\n")
    problem_10()
