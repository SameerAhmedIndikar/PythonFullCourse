# # Lists in Python
# # A list is a collection of items that can be of any data type, including strings, integers,
# # floats, and other lists. Lists are denoted by square brackets [] and are ordered,
# # meaning that items have a specific position in the list.
# # Lists are mutable, meaning that they can be modified after they are created.

# # Initialize a list with different data types
data = ["mango", "apple", "guava", "tomato", "23", 23, 23.5, True]

# # Print the entire list
print("Entire List:", data)

# # Accessing list elements
print("First Item:", data[0])  # prints the first item in the list
print("Last Item:", data[-1])  # prints the last item in the list

# # List Methods
# # 1. Append: Adds an element to the end of the list
data.append("orange")
print("List after append:", data)

# # 2. Extend: Adds multiple elements to the end of the list
data.extend(["grape", "pineapple"])
print("List after extend:", data)

# # 3. Insert: Inserts an element at a specified position in the list
data.insert(2, "watermelon")
print("List after insert:", data)

# # 4. Remove: Removes the first occurrence of an element in the list
data.remove("apple")
print("List after remove:", data)

# # 5. Pop: Removes and returns an element at a specified position in the list
popped_item = data.pop(1)
print("Popped Item:", popped_item)
print("List after pop:", data)

# # 6. Index: Returns the index of the first occurrence of an element in the list
index = data.index("guava")
print("Index of 'guava':", index)

# # 7. Count: Returns the number of occurrences of an element in the list
count = data.count("23")
print("Count of '23':", count)

# # 8. Sort: Sorts the list in ascending order
# # Since the list has mixed data types, we cannot sort it directly
# # We'll sort only the string elements
# string_elements = [item for item in data if isinstance(item, str)]
# string_elements.sort()
# print("Sorted String Elements Only:", string_elements)

# # 9. Reverse: Reverses the order of the original list
# data.reverse()
# print("Reversed Original List:", data)
