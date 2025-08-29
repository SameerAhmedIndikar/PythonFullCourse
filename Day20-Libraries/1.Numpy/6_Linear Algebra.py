# 6_Linear Algebra.py
# Linear Algebra with NumPy

import numpy as np

# Creating matrices
print("=== Creating Matrices ===")
matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])

print("Matrix 1:")
print(matrix1)
print("Matrix 2:")
print(matrix2)

# Matrix operations
print("\n=== Matrix Operations ===")

# Matrix addition
print("Matrix Addition:")
print(matrix1 + matrix2)

# Matrix subtraction
print("Matrix Subtraction:")
print(matrix1 - matrix2)

# Matrix multiplication (element-wise)
print("Element-wise Multiplication:")
print(matrix1 * matrix2)

# Matrix multiplication (dot product)
print("Matrix Multiplication (dot product):")
print(np.dot(matrix1, matrix2))

# Matrix-vector multiplication
vector = np.array([1, 2])
print("Vector:", vector)
print("Matrix-Vector Multiplication:")
print(np.dot(matrix1, vector))

# Transpose
print("\n=== Transpose ===")
print("Matrix 1:")
print(matrix1)
print("Transpose of Matrix 1:")
print(matrix1.T)

# Determinant
print("\n=== Determinant ===")
det = np.linalg.det(matrix1)
print("Determinant of Matrix 1:", det)

# Inverse
print("\n=== Inverse ===")
try:
    inv = np.linalg.inv(matrix1)
    print("Inverse of Matrix 1:")
    print(inv)
    
    # Verification: A * A^-1 = I (Identity matrix)
    print("Verification (A * A^-1):")
    print(np.dot(matrix1, inv))
except np.linalg.LinAlgError:
    print("Matrix is singular and cannot be inverted.")

# Eigenvalues and Eigenvectors
print("\n=== Eigenvalues and Eigenvectors ===")
eigenvalues, eigenvectors = np.linalg.eig(matrix1)
print("Eigenvalues of Matrix 1:", eigenvalues)
print("Eigenvectors of Matrix 1:")
print(eigenvectors)

# Solving linear systems
print("\n=== Solving Linear Systems ===")
# Solve Ax = b
A = np.array([[3, 1], [1, 2]])
b = np.array([9, 8])
print("Matrix A:")
print(A)
print("Vector b:", b)

x = np.linalg.solve(A, b)
print("Solution x for Ax = b:", x)

# Verification
print("Verification (A * x):")
print(np.dot(A, x))

# Singular Value Decomposition (SVD)
print("\n=== Singular Value Decomposition (SVD) ===")
U, s, Vt = np.linalg.svd(matrix1)
print("Matrix 1:")
print(matrix1)
print("U matrix:")
print(U)
print("Singular values:", s)
print("V transpose matrix:")
print(Vt)

# Rank of a matrix
print("\n=== Rank of a Matrix ===")
rank = np.linalg.matrix_rank(matrix1)
print("Rank of Matrix 1:", rank)

# Trace of a matrix
print("\n=== Trace of a Matrix ===")
trace = np.trace(matrix1)
print("Trace of Matrix 1:", trace)

# Norm of a matrix/vector
print("\n=== Norm ===")
vector = np.array([3, 4])
print("Vector:", vector)
print("Norm of vector:", np.linalg.norm(vector))

print("Frobenius norm of Matrix 1:", np.linalg.norm(matrix1, 'fro'))
