"""Matrix operations 2: identity, transpose, inverse, and solving A v = b.

Theory: ../01-01-theory/01-01-04-matrix-operations-2.md
"""
import numpy as np

A = np.array([[1., 2.],
              [3., 4.]])
B = np.array([[5., 6.],
              [7., 8.]])

# 1. Identity
I = np.eye(2)
print("I =\n", I)
print("A @ I == A ?", np.array_equal(A @ I, A), "| I @ A == A ?", np.array_equal(I @ A, A))

# 2. Transpose: rows <-> columns
print("A.T =\n", A.T)                                   # [[1 3] [2 4]]
P = np.array([[1, 2, 3],
              [4, 5, 6]])
print("P is", P.shape, "-> P.T is", P.T.shape)          # (2, 3) -> (3, 2)
print("(A @ B).T == B.T @ A.T ?", np.array_equal((A @ B).T, B.T @ A.T))   # True: order flips

M = np.array([[3., 0.],
              [4., 5.]])
print("M.T @ M =\n", M.T @ M, "symmetric?", np.array_equal(M.T @ M, (M.T @ M).T))

u = np.array([1., 2.])
v = np.array([3., 4.])
print("dot product u . v =", u @ v)                     # 1*3 + 2*4 = 11

# 3. Inverse
print("det(A) =", round(np.linalg.det(A), 6))           # 1*4 - 2*3 = -2
A_inv = np.linalg.inv(A)
print("inv(A) =\n", A_inv)                              # [[-2.   1. ] [ 1.5 -0.5]]
print("A @ inv(A) =\n", np.round(A @ A_inv, 10))        # identity (rounding hides tiny float errors)


# the 2 x 2 formula by hand: swap a and d, negate b and c, divide by det
def inverse_2x2(m):
    (a, b), (c, d) = m
    det = a * d - b * c
    return np.array([[d, -b],
                     [-c, a]]) / det


print("formula matches NumPy?", np.allclose(inverse_2x2(A), A_inv))   # True

# 4. The two-lines system: 2x + y = 8, x - y = 1
S = np.array([[2., 1.],
              [1., -1.]])
b = np.array([8., 1.])
print("inv(S) =\n", inverse_2x2(S))                     # [[1/3 1/3] [1/3 -2/3]]
print("v = inv(S) @ b =", inverse_2x2(S) @ b)           # [3. 2.]
print("np.linalg.solve(S, b) =", np.linalg.solve(S, b)) # same answer, the recommended way

# 5. A singular matrix has no inverse
singular = np.array([[1., 2.],
                     [2., 4.]])
print("det(singular) =", np.linalg.det(singular))       # 0
try:
    np.linalg.inv(singular)
except np.linalg.LinAlgError as e:
    print("inv(singular) fails:", e)

# rules
print("inv(A @ B) == inv(B) @ inv(A) ?", np.allclose(np.linalg.inv(A @ B), np.linalg.inv(B) @ A_inv))
print("inv(A.T) == inv(A).T ?", np.allclose(np.linalg.inv(A.T), A_inv.T))
