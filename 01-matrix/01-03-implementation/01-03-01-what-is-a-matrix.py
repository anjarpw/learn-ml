"""What is a matrix? Size M x N (rows x columns), notation and indexing.

Theory: ../01-01-theory/01-01-01-what-is-a-matrix.md
"""
import numpy as np

# A matrix is a rectangle of numbers. This one has 2 rows and 3 columns: a 2 x 3 matrix.
A = np.array([[1, 2, 3],
              [4, 5, 6]])

print("A =")
print(A)
print("shape (rows, columns):", A.shape)          # (2, 3)  ->  M = 2, N = 3
M, N = A.shape
print(f"A is {M} x {N}, so it holds {A.size} numbers")

# Element a_ij = row i, column j. Maths counts from 1, Python counts from 0.
print("a_12 (row 1, col 2 in maths) =", A[0, 1])  # 2
print("a_23 (row 2, col 3 in maths) =", A[1, 2])  # 6

# Whole rows and columns
print("row 1    :", A[0])        # [1 2 3]
print("column 2 :", A[:, 1])     # [2 5]

# Some common shapes
square = np.array([[2, 1],
                   [1, -1]])               # 2 x 2: square (M = N)
column = np.array([[8],
                   [1]])                   # 2 x 1: column vector
row = np.array([[3, 2]])                   # 1 x 2: row vector
for name, m in [("square", square), ("column vector", column), ("row vector", row)]:
    print(f"{name:14s} shape {m.shape}")

# Transpose: rows become columns, so an M x N matrix becomes N x M
print("A transposed (3 x 2):")
print(A.T)

# Matrix times vector: each row of the matrix "dots" with the vector.
v = np.array([3, 2])
print("square @ [3, 2] =", square @ v)     # [2*3 + 1*2, 1*3 - 1*2] = [8 1]
