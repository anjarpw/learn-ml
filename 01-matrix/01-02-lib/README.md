# NumPy

NumPy is the Python library for working with arrays of numbers: vectors, matrices and beyond.
It does the maths in fast compiled code, so one line like `A @ B` replaces a pair of nested loops.
Almost every ML library (pandas, scikit-learn, PyTorch, TensorFlow) is built on or works with NumPy arrays.

This page is only a quick map of what NumPy can do. Every detail, with runnable code, is in
[01-03 Implementation](../01-03-implementation/README.md).

Install it once: `python -m pip install numpy`

## What you can do with it

All snippets start with `import numpy as np`.

| Task | Example | In detail |
|------|---------|-----------|
| Create arrays | `np.array([[1, 2], [3, 4]])`, `np.zeros((2, 3))`, `np.eye(3)`, `np.arange(6)` | [01-03-01](../01-03-implementation/01-03-01-what-is-a-matrix.py) |
| Shape and reshape | `A.shape`, `np.arange(6).reshape(2, 3)` | [01-03-01](../01-03-implementation/01-03-01-what-is-a-matrix.py) |
| Indexing and slicing | `A[0, 1]` (counts from 0), `A[:, 1]` (a column) | [01-03-01](../01-03-implementation/01-03-01-what-is-a-matrix.py) |
| Elementwise maths | `A + B`, `2 * A`, `A * B`, `np.sqrt(A)` | [01-03-03](../01-03-implementation/01-03-03-matrix-operations-1.py) |
| Broadcasting | `A + np.array([10, 20])` adds the row to every row of `A` | |
| Matrix product | `A @ B` (same as `np.dot(A, B)`) | [01-03-03](../01-03-implementation/01-03-03-matrix-operations-1.py) |
| Transpose, inverse, determinant | `A.T`, `np.linalg.inv(A)`, `np.linalg.det(A)` | [01-03-04](../01-03-implementation/01-03-04-matrix-operations-2.py) |
| Solve `A v = b` | `np.linalg.solve(A, b)` | [01-03-02](../01-03-implementation/01-03-02-two-lines-intersect.py) |
| Eigenvalues and eigenvectors | `np.linalg.eig(A)` | [01-03-05](../01-03-implementation/01-03-05-eigenvalues-eigenvectors.py) |
| Singular value decomposition | `np.linalg.svd(M)` | [01-03-06](../01-03-implementation/01-03-06-singular-value-decomposition.py) |
| Aggregation | `A.sum()`, `A.mean(axis=0)`, `A.max()` | |
| Random numbers | `rng = np.random.default_rng(0)`, `rng.normal(size=(2, 3))` | |

Two things that trip people up:

- `A * B` multiplies element by element. The matrix product is `A @ B`.
- Python counts from 0, so the maths entry `a_12` is `A[0, 1]`.

---

**Back:** [← Matrix theory](../01-01-theory/README.md) · **Next:** [01-03 Implementation →](../01-03-implementation/README.md)
