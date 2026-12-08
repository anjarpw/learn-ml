"""Eigenvalues and eigenvectors: A v = lambda v.

Theory: ../01-01-theory/01-01-05-eigenvalues-eigenvectors.md
"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)

A = np.array([[2., 1.],
              [1., 2.]])

# 1. Check the guesses from the theory page
v = np.array([1., 1.])
x = np.array([1., 0.])
print("A @ [1, 1] =", A @ v, "= 3 * [1, 1]")     # [3. 3.]: eigenvector, lambda = 3
print("A @ [1, 0] =", A @ x, "-> turned")         # [2. 1.]: not an eigenvector

# 2. Characteristic polynomial: det(A - lambda I) = lambda^2 - 4 lambda + 3
coeffs = np.poly(A)                               # coefficients of det(lambda I - A)
print("characteristic polynomial coefficients:", coeffs)   # [ 1. -4.  3.]
print("its roots (the eigenvalues):", np.roots(coeffs))    # [3. 1.]

# 3. Let NumPy do it. eigh is for symmetric matrices: real output, ascending order
vals, vecs = np.linalg.eigh(A)
print("eigenvalues:", vals)                       # [1. 3.]
print("eigenvectors (as columns):\n", vecs)       # unit length, sign may differ from the page
for lam, q in zip(vals, vecs.T):
    print(f"lambda = {lam:.0f}: A @ v = {A @ q}, lambda * v = {lam * q}, equal: {np.allclose(A @ q, lam * q)}")

# 4. Quick checks: sum = trace, product = determinant
print("sum of eigenvalues", vals.sum(), "= trace", np.trace(A))
print("product of eigenvalues", vals.prod(), "= det", round(np.linalg.det(A), 6))

# 5. Eigen-decomposition A = Q Lambda Q^T (symmetric, so Q^-1 = Q^T)
Q, L = vecs, np.diag(vals)
print("Q @ Lambda @ Q.T == A ?", np.allclose(Q @ L @ Q.T, A))
print("A^2 via Q Lambda^2 Q^T =\n", Q @ np.diag(vals ** 2) @ Q.T)   # [[5 4] [4 5]]
A10 = Q @ np.diag(vals ** 10) @ Q.T
print("A^10 via eigenvalues matches matrix_power?", np.allclose(A10, np.linalg.matrix_power(A, 10)))

# 6. A 90 degree rotation has no real eigenvectors. eig (not eigh) for non-symmetric matrices
R = np.array([[0., -1.],
              [1., 0.]])
print("rotation eigenvalues:", np.linalg.eig(R).eigenvalues)        # [0.+1.j 0.-1.j]
