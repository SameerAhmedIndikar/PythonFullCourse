# 4_Array Manipulation.py
# NumPy Array Manipulation

import numpy as np

# Reshaping Arrays
print("=== Reshaping Arrays ===")
arr = np.arange(12)
print("Original Array:", arr)

# Reshape to 3x4
reshaped = arr.reshape(3, 4)
print("Reshaped to 3x4:")
print(reshaped)

# Reshape to 2x2x3
reshaped_3d = arr.reshape(2, 2, 3)
print("Reshaped to 2x2x3:")
print(reshaped_3d)

# Flattening Arrays
print("\n=== Flattening Arrays ===")
multi_arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Multi-dimensional Array:")
print(multi_arr)

# Flatten
flattened = multi_arr.flatten()
print("Flattened Array:", flattened)

# Ravel (returns a view when possible)
raveled = multi_arr.ravel()
print("Raveled Array:", raveled)

# Joining Arrays
print("\n=== Joining Arrays ===")
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print("Array 1:", arr1)
print("Array 2:", arr2)

# Concatenate
concatenated = np.concatenate((arr1, arr2))
print("Concatenated Array:", concatenated)

# Stack arrays
stacked = np.stack((arr1, arr2))
print("Stacked Arrays:")
print(stacked)

# Horizontal stack
hstacked = np.hstack((arr1, arr2))
print("Horizontally Stacked:", hstacked)

# Vertical stack
vstacked = np.vstack((arr1, arr2))
print("Vertically Stacked:")
print(vstacked)

# Splitting Arrays
print("\n=== Splitting Arrays ===")
arr = np.arange(10)
print("Original Array:", arr)

# Split into 2 parts
split = np.split(arr, 2)
print("Split into 2 parts:", split)

# Split at specific indices
split_at = np.split(arr, [3, 7])
print("Split at indices 3 and 7:", split_at)

# Splitting 2D arrays
arr_2d = np.arange(12).reshape(3, 4)
print("2D Array:")
print(arr_2d)

# Split along axis 0 (rows)
split_rows = np.split(arr_2d, 3, axis=0)
print("Split along rows:", split_rows)

# Split along axis 1 (columns)
split_cols = np.split(arr_2d, 2, axis=1)
print("Split along columns:", split_cols)

# Transpose and Rearranging
print("\n=== Transpose and Rearranging ===")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("Original Array:")
print(arr)

# Transpose
transposed = arr.T
print("Transposed Array:")
print(transposed)

# Move axis
arr_3d = np.arange(24).reshape(2, 3, 4)
print("3D Array Shape:", arr_3d.shape)
moved_axis = np.moveaxis(arr_3d, 0, -1)
print("After moving axis 0 to last position, shape:", moved_axis.shape)

# Repeat elements
arr = np.array([1, 2, 3])
repeated = np.repeat(arr, 3)
print("Original Array:", arr)
print("Repeated Elements:", repeated)

# Tile arrays
tiled = np.tile(arr, 2)
print("Tiled Array:", tiled)
arr = np.array([10, 20, 30, 40])
print(arr[1])        # 20
print(arr[1:3])      # [20 30]