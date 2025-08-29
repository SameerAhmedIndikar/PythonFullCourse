# 1_intro.py
# Introduction to NumPy

import numpy as np

print("=== Comparing Standard Python vs NumPy ===\n")

# Example 1: Array/List Creation
print("1. Array/List Creation")
print("Standard Python:")
py_list = [1, 2, 3, 4, 5]
print("List:", py_list)

print("\nNumPy:")
np_array = np.array([1, 2, 3, 4, 5])
print("Array:", np_array)
print("Array Shape:", np_array.shape)
print("Array Data Type:", np_array.dtype)

# # Example 2: Mathematical Operations on Arrays/Lists
# print("\n\n2. Mathematical Operations")
# print("Standard Python:")
# py_list1 = [1, 2, 3, 4, 5]
# py_list2 = [6, 7, 8, 9, 10]
# py_sum = [a + b for a, b in zip(py_list1, py_list2)]
# py_squared = [x**2 for x in py_list1]
# print("List 1:", py_list1)
# print("List 2:", py_list2)
# print("Sum (element-wise):", py_sum)
# print("Squared (each element):", py_squared)

# print("\nNumPy:")
# np_array1 = np.array([1, 2, 3, 4, 5])
# np_array2 = np.array([6, 7, 8, 9, 10])
# np_sum = np_array1 + np_array2
# np_squared = np_array1 ** 2
# print("Array 1:", np_array1)
# print("Array 2:", np_array2)
# print("Sum (element-wise):", np_sum)
# print("Squared (each element):", np_squared)

# # Example 3: Working with 2D Structures
# print("\n\n3. Working with 2D Structures")
# print("Standard Python:")
# py_2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# print("2D List:")
# for row in py_2d:
#     print(row)

# # To perform operations on all elements, we need nested loops
# py_squared_2d = [[x**2 for x in row] for row in py_2d]
# print("Squared (each element):")
# for row in py_squared_2d:
#     print(row)

print("\nNumPy:")
np_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2D Array:")
print(np_2d)
print("Squared (each element):")
print(np_2d ** 2)
print("Array Shape:", np_2d.shape)

# # Example 4: Built-in Functions
print("\n\n4. Built-in Functions")
print("Standard Python:")
py_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
py_mean = sum(py_list) / len(py_list)
py_sum_total = sum(py_list)
print("List:", py_list)
print("Mean:", py_mean)
print("Sum:", py_sum_total)

print("\nNumPy:")
np_array = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
np_mean = np.mean(np_array)
np_sum_total = np.sum(np_array)
print("Array:", np_array)
print("Mean:", np_mean)
print("Sum:", np_sum_total)

# print("\n\n=== Additional NumPy Features ===\n")

# Creating arrays with different dimensions
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D Array:")
print(arr_2d)
print("2D Array Shape:", arr_2d.shape)

# Creating arrays with specific values
zeros = np.zeros((3, 4))
print("\nArray of Zeros:")
print(zeros)

ones = np.ones((2, 3))
print("\nArray of Ones:")
print(ones)

# # Creating arrays with a range of values
# range_arr = np.arange(0, 10, 2)
# print("\nArray with Range of Values:")
# print(range_arr)

# # Creating arrays with linearly spaced values
# linspace_arr = np.linspace(0, 1, 5)
# print("\nArray with Linearly Spaced Values:")
# print(linspace_arr)
