# 6_WalrusExcersize.py
# 10 Walrus Operator Exercise Questions with Answer Code in Python

def exercise_1():
    # Question: Use walrus operator to assign and check a variable in an if statement.
    if (n := 10) > 5:
        return f"n is greater than 5: {n}"
    return "n is not greater than 5"

def exercise_2():
    # Question: Use walrus operator in a while loop to read input until 'stop' is entered.
    inputs = []
    # Commented out to avoid blocking input during automated runs
    # while (line := input("Enter text (type 'stop' to end): ")) != "stop":
    #     inputs.append(line)
    # return inputs
    return "Input loop example (commented out)"

def exercise_3():
    # Question: Use walrus operator inside a list comprehension to filter squares > 10.
    nums = [1, 2, 3, 4, 5]
    return [y for x in nums if (y := x**2) > 10]

def exercise_4():
    # Question: Use walrus operator to avoid repeated function calls in condition.
    def get_data():
        return [1, 2, 3, 4]
    if (data := get_data()) and len(data) > 3:
        return f"Data has more than 3 elements: {data}"
    return "Data has 3 or fewer elements"

def exercise_5():
    # Question: Use walrus operator to assign and print length of a string.
    s = "Hello, world!"
    if (length := len(s)) > 5:
        return f"String length is {length}"
    return "String too short"

def exercise_6():
    # Question: Use walrus operator in a for loop to assign and print squares.
    results = []
    for x in range(5):
        if (square := x*x) % 2 == 0:
            results.append(square)
    return results

def exercise_7():
    # Question: Use walrus operator to assign and check a dictionary value.
    d = {'a': 1, 'b': 2}
    if (val := d.get('b')) is not None:
        return f"Value for 'b' is {val}"
    return "Key not found"

def exercise_8():
    # Question: Use walrus operator to assign and check regex match.
    import re
    text = "My phone number is 123-456-7890."
    if (match := re.search(r"\d{3}-\d{3}-\d{4}", text)):
        return f"Found phone number: {match.group()}"
    return "No phone number found"

def exercise_9():
    # Question: Use walrus operator to assign and check list length in condition.
    lst = [1, 2, 3, 4, 5]
    if (length := len(lst)) == 5:
        return f"List length is exactly 5: {length}"
    return "List length is not 5"

def exercise_10():
    # Question: Use walrus operator to assign and check input length (example).
    # Commented out to avoid blocking input during automated runs
    # if (user_input := input("Enter something: ")) and len(user_input) > 3:
    #     return f"Input is long enough: {user_input}"
    # return "Input too short or empty"
    return "Input length check example (commented out)"

if __name__ == "__main__":
    print("Exercise 1:", exercise_1())
    print("Exercise 2:", exercise_2())
    print("Exercise 3:", exercise_3())
    print("Exercise 4:", exercise_4())
    print("Exercise 5:", exercise_5())
    print("Exercise 6:", exercise_6())
    print("Exercise 7:", exercise_7())
    print("Exercise 8:", exercise_8())
    print("Exercise 9:", exercise_9())
    print("Exercise 10:", exercise_10())
