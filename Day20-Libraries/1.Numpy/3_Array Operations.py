# 3_Array Operations.py
# NumPy Array Operations

import numpy as np

# Arithmetic Operations
print("=== Arithmetic Operations ===")
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

print("Array 1:", arr1)
print("Array 2:", arr2)

# Element-wise operations
print("Addition:", arr1 + arr2)
print("Subtraction:", arr1 - arr2)
print("Multiplication:", arr1 * arr2)
print("Division:", arr1 / arr2)

# Scalar operations
print("Array 1 + 10:", arr1 + 10)
print("Array 1 squared:", arr1 ** 2)

# Statistical Operations
print("\n=== Statistical Operations ===")
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print("Data:", data)
print("Mean:", np.mean(data))
print("Median:", np.median(data))
print("Standard Deviation:", np.std(data))
print("Variance:", np.var(data))
print("Minimum:", np.min(data))
print("Maximum:", np.max(data))

# Matrix Operations
print("\n=== Matrix Operations ===")
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])

print("Matrix 1:")
print(matrix1)
print("Matrix 2:")
print(matrix2)

# Matrix multiplication
print("Matrix Multiplication:")
print(np.dot(matrix1, matrix2))

# Transpose
print("Transpose of Matrix 1:")
print(matrix1.T)

# Determinant
print("Determinant of Matrix 1:", np.linalg.det(matrix1))

# Universal Functions (ufuncs)
print("\n=== Universal Functions ===")
arr = np.array([0, 30, 45, 60, 90])

print("Original Array (degrees):", arr)
print("Sin values:", np.sin(np.radians(arr)))
print("Cos values:", np.cos(np.radians(arr)))

# Rounding
float_arr = np.array([1.23, 4.56, 7.89])
print("Original Array:", float_arr)
print("Rounded Array:", np.round(float_arr, 1))

# Aggregate Functions
print("\n=== Aggregate Functions ===")
arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:")
print(arr)
print("Sum of all elements:", np.sum(arr))
print("Sum along axis 0 (columns):", np.sum(arr, axis=0))
print("Sum along axis 1 (rows):", np.sum(arr, axis=1))
print("Cumulative sum:", np.cumsum(arr))









