# 5_Advanced Indexing.py
# Advanced Indexing in NumPy

import numpy as np

# Fancy Indexing
print("=== Fancy Indexing ===")
arr = np.array([10, 20, 30, 40, 50])
print("Original Array:", arr)

# Using integer arrays for indexing
indices = np.array([0, 2, 4])
print("Elements at indices [0, 2, 4]:", arr[indices])

# 2D array fancy indexing
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\n2D Array:")
print(arr_2d)

# Selecting specific rows and columns
rows = np.array([0, 2])
cols = np.array([1, 2])
print("Elements at rows [0, 2] and cols [1, 2]:", arr_2d[rows, cols])

# Boolean Indexing
print("\n=== Boolean Indexing ===")
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Original Array:", arr)

# Create a boolean mask
mask = arr > 5
print("Boolean mask (elements > 5):", mask)
print("Elements greater than 5:", arr[mask])

# Combining conditions
combined_mask = (arr > 3) & (arr < 8)
print("Elements between 3 and 8:", arr[combined_mask])

# Using boolean indexing to modify arrays
arr[arr > 5] = 0
print("Array after setting elements > 5 to 0:", arr)

# Indexing with Ellipsis
print("\n=== Indexing with Ellipsis ===")
arr_3d = np.arange(24).reshape(2, 3, 4)
print("3D Array:")
print(arr_3d)

# Using ellipsis to select all dimensions except the last
print("First column of last dimension:")
print(arr_3d[..., 0])

# Using ellipsis to select all dimensions except the first
print("First row of first dimension:")
print(arr_3d[0, ...])

# Indexing with New Axis
print("\n=== Indexing with New Axis ===")
arr = np.array([1, 2, 3])
print("Original Array:", arr)
print("Shape:", arr.shape)

# Adding new axis
arr_newaxis = arr[np.newaxis, :]
print("With new axis (row vector):", arr_newaxis)
print("Shape:", arr_newaxis.shape)

arr_newaxis2 = arr[:, np.newaxis]
print("With new axis (column vector):", arr_newaxis2)
print("Shape:", arr_newaxis2.shape)

# Advanced Indexing Techniques
print("\n=== Advanced Indexing Techniques ===")
# Using take() function
arr = np.array([10, 20, 30, 40, 50])
indices = [0, 2, 4]
print("Original Array:", arr)
print("Using take() with indices [0, 2, 4]:", np.take(arr, indices))

# Using choose() function
choices = [np.array([1, 2, 3]), np.array([10, 20, 30]), np.array([100, 200, 300])]
selection = [0, 1, 2]
print("\nChoices:")
for i, choice in enumerate(choices):
    print(f"  Choice {i}:", choice)
print("Selection:", selection)
print("Result of choose():", np.choose(selection, choices))

# Using where() for conditional indexing
arr = np.array([1, 2, 3, 4, 5, 6])
condition = arr > 3
print("\nOriginal Array:", arr)
print("Condition (elements > 3):", condition)
print("Elements where condition is True:", np.where(condition, arr, 0))
print("Indices where condition is True:", np.where(condition))
