"""Singular value decomposition: M = U Sigma V^T.

Theory: ../01-01-theory/01-01-06-singular-value-decomposition.md
"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)

M = np.array([[3., 0.],
              [4., 5.]])

# 1. By hand, the same steps as the theory page
MtM = M.T @ M
print("M^T M =\n", MtM)                           # [[25 20] [20 25]]
lam, V = np.linalg.eigh(MtM)                      # ascending order
order = np.argsort(lam)[::-1]                     # largest first
lam, V = lam[order], V[:, order]
print("eigenvalues of M^T M:", lam)               # [45.  5.]

sigma = np.sqrt(lam)
print("singular values:", sigma)                  # [6.7082 2.2361] = [3*sqrt(5), sqrt(5)]

U = (M @ V) / sigma                               # u_i = M v_i / sigma_i (column by column)
print("U^T U = I ?", np.allclose(U.T @ U, np.eye(2)))
print("U @ Sigma @ V^T == M ?", np.allclose(U @ np.diag(sigma) @ V.T, M))

# 2. NumPy's built-in SVD (signs may differ from the hand version, the product is the same)
U2, S2, Vt2 = np.linalg.svd(M)
print("np.linalg.svd singular values:", S2)
print("U2 =\n", U2)
print("Vt2 =\n", Vt2)
print("U2 @ diag(S2) @ Vt2 == M ?", np.allclose(U2 @ np.diag(S2) @ Vt2, M))
print("det(U2), det(Vt2):", round(np.linalg.det(U2)), round(np.linalg.det(Vt2)), "(-1 means a mirror)")

# 3. The unit circle becomes an ellipse with half-axes sigma_1 and sigma_2
t = np.linspace(0, 2 * np.pi, 2000)
ellipse = M @ np.vstack([np.cos(t), np.sin(t)])
lengths = np.linalg.norm(ellipse, axis=0)
print(f"longest / shortest point on the ellipse: {lengths.max():.3f} / {lengths.min():.3f}")

# 4. Rank-1 approximation: keep only the largest piece sigma_1 u_1 v_1^T
M1 = S2[0] * np.outer(U2[:, 0], Vt2[0])
print("M1 =\n", M1)                               # [[1.5 1.5] [4.5 4.5]]
print("M - M1 =\n", M - M1)                       # [[ 1.5 -1.5] [-0.5  0.5]]
print("size of the error (2-norm):", round(np.linalg.norm(M - M1, 2), 4), "= sigma_2")
