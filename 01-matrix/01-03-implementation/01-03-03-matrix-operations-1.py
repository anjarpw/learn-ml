"""Matrix operations 1: addition, subtraction, scalar multiple, multiplication, associativity.

Theory: ../01-01-theory/01-01-03-matrix-operations-1.md
"""
import numpy as np

A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])
C = np.array([[1, 0],
              [2, 1]])

# 1. Addition and subtraction: element by element, same size only
print("A + B =\n", A + B)          # [[ 6  8] [10 12]]
print("A - B =\n", A - B)          # [[-4 -4] [-4 -4]]

# 2. Scalar multiple
print("3 A =\n", 3 * A)            # [[ 3  6] [ 9 12]]

# 3. Matrix multiplication: row times column. In NumPy use @ (not *)
AB = A @ B
print("A @ B =\n", AB)             # [[19 22] [43 50]]
print("(A @ B)[1, 0] = row 2 of A . column 1 of B =", A[1, :] @ B[:, 0])   # 3*5 + 4*7 = 43

# sizes: (2 x 3) @ (3 x 2) -> (2 x 2)
P = np.array([[1, 2, 3],
              [4, 5, 6]])
Q = np.array([[1, 0],
              [2, 1],
              [0, 1]])
print("P @ Q =\n", P @ Q)          # [[ 5  5] [14 11]]
try:
    Q @ Q                          # (3 x 2) @ (3 x 2): inner sizes 2 and 3 do not match
except ValueError as e:
    print("Q @ Q fails:", e)

# order matters: A B != B A
print("B @ A =\n", B @ A)          # [[23 34] [31 46]]
print("A @ B == B @ A ?", np.array_equal(A @ B, B @ A))   # False

# * is the element-wise (Hadamard) product, a different operation
print("A * B (element-wise) =\n", A * B)                  # [[ 5 12] [21 32]]

# 4. Associativity: (A B) C = A (B C)
left = (A @ B) @ C
right = A @ (B @ C)
print("B @ C =\n", B @ C)          # [[17  6] [23  8]]
print("(A @ B) @ C =\n", left)     # [[ 63  22] [143  50]]
print("A @ (B @ C) =\n", right)
print("same?", np.array_equal(left, right))               # True


# same answer, different amount of work
def cost(m, n, p):
    """multiplications needed for an (m x n) @ (n x p) product"""
    return m * n * p


# A: 10 x 1000, B: 1000 x 2, C: 2 x 500
print("work (A B) C:", f"{cost(10, 1000, 2) + cost(10, 2, 500):,}")        # 30,000
print("work A (B C):", f"{cost(1000, 2, 500) + cost(10, 1000, 500):,}")    # 6,000,000

# 5. Distributive: A (B + C) = A B + A C
print("A (B + C) == A B + A C ?", np.array_equal(A @ (B + C), A @ B + A @ C))   # True
