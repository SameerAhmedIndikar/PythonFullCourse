# 2_NumPy Arrays.py
# Working with NumPy Arrays

import numpy as np

# Array Creation Methods
print("=== Array Creation Methods ===")

# From a list
list_arr = np.array([1, 2, 3, 4, 5])
print("From List:", list_arr)

# From a tuple
tuple_arr = np.array((6, 7, 8, 9, 10))
print("From Tuple:", tuple_arr)

# Multi-dimensional array
multi_arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Multi-dimensional Array:")
print(multi_arr)

# Using special functions
zeros_arr = np.zeros((2, 3))
print("\nZeros Array:")
print(zeros_arr)

ones_arr = np.ones((3, 2))
print("\nOnes Array:")
print(ones_arr)

full_arr = np.full((2, 2), 7)
print("\nFull Array (filled with 7):")
print(full_arr)

# Array Attributes
print("\n=== Array Attributes ===")
print("Shape:", multi_arr.shape)
print("Number of dimensions:", multi_arr.ndim)
print("Data type:", multi_arr.dtype)
print("Size (total elements):", multi_arr.size)
print("Bytes per element:", multi_arr.itemsize)

# Array Indexing and Slicing
print("\n=== Array Indexing and Slicing ===")
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])

# Accessing elements
print("Element at (0, 1):", arr[0, 1])
print("Element at (2, 3):", arr[2, 3])

# Slicing
print("First row:", arr[0, :])
print("First column:", arr[:, 0])
print("Subarray (first 2 rows, first 2 columns):")
print(arr[0:2, 0:2])

# Boolean Indexing
print("\n=== Boolean Indexing ===")
bool_arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Original Array:", bool_arr)
print("Elements greater than 5:", bool_arr[bool_arr > 5])
print("Even elements:", bool_arr[bool_arr % 2 == 0])
