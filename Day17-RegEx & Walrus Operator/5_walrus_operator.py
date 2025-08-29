# 5_walrus_operator.py
# Examples and explanations of the Python Walrus Operator (:=)

def example_basic_usage():
    # Assign and return a value in a single expression
    if (n := len("Hello World")) > 5:
        print(f"String is too long ({n} characters)")

def example_while_loop():
    # Use walrus operator to read input until empty string is entered
    inputs = []
    while (line := input("Enter text (empty to stop): ")) != "":
        inputs.append(line)
    print("You entered:", inputs)

def example_list_comprehension():
    # Use walrus operator inside list comprehension
    nums = [1, 2, 3, 4, 5]
    squares = [y := x**2 for x in nums if y > 10]
    print("Squares greater than 10:", squares)

def example_combined_conditions():
    # Use walrus operator to avoid repeated function calls
    def get_data():
        print("Fetching data...")
        return [1, 2, 3]

    if (data := get_data()) and len(data) > 2:
        print("Data has more than 2 elements:", data)

if __name__ == "__main__":
    print("Example: Basic Usage")
    example_basic_usage()
    print("\nExample: While Loop")
    # Commented out to avoid blocking input during automated runs
    # example_while_loop()
    print("\nExample: List Comprehension")
    example_list_comprehension()
    print("\nExample: Combined Conditions")
    example_combined_conditions()
