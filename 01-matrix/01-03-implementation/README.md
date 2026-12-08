# Matrix Implementation in Python

Every example from [01-01 Matrix theory](../01-01-theory/README.md), done with NumPy.
Read the theory page first, then run the matching script and compare the numbers with the ones worked by hand.

## Summary

| # | Topic | Theory | Example |
|---|-------|--------|---------|
| 1 | What is a matrix | [What is a matrix?](../01-01-theory/01-01-01-what-is-a-matrix.md) | [01-03-01-what-is-a-matrix.py](01-03-01-what-is-a-matrix.py) |
| 2 | Two lines, one crossing point | [Two lines, one crossing point](../01-01-theory/01-01-02-two-lines-intersect.md) | [01-03-02-two-lines-intersect.py](01-03-02-two-lines-intersect.py) |
| 3 | Matrix operations 1 | [addition, multiplication, associativity](../01-01-theory/01-01-03-matrix-operations-1.md) | [01-03-03-matrix-operations-1.py](01-03-03-matrix-operations-1.py) |
| 4 | Matrix operations 2 | [identity, transpose, inverse](../01-01-theory/01-01-04-matrix-operations-2.md) | [01-03-04-matrix-operations-2.py](01-03-04-matrix-operations-2.py) |
| 5 | Eigenvalues and eigenvectors | [eigen page](../01-01-theory/01-01-05-eigenvalues-eigenvectors.md) | [01-03-05-eigenvalues-eigenvectors.py](01-03-05-eigenvalues-eigenvectors.py) |
| 6 | Singular value decomposition | [SVD page](../01-01-theory/01-01-06-singular-value-decomposition.md) | [01-03-06-singular-value-decomposition.py](01-03-06-singular-value-decomposition.py) |

## How to run

### 1. Check Python and install the libraries

Open a terminal and run:

```bash
python --version
```

On Windows, if `python` is not found or opens the Microsoft Store, use `py` instead (`py --version`) and type `py` wherever this guide says `python`.

These examples need NumPy and Matplotlib. Install them once:

```bash
python -m pip install numpy matplotlib
```

### 2. Open a terminal in this folder

- **Windows, File Explorer:** open `learn-ml\01-matrix\01-03-implementation`, click the address bar, type `cmd` and press Enter. (Or right-click empty space in the folder and choose **Open in Terminal**.)
- **Windows, any terminal:** `cd C:\Users\anjar\works\projects\learn-ml\01-matrix\01-03-implementation`
- **VS Code:** open the `learn-ml` folder, then **Terminal > New Terminal** and run `cd 01-matrix\01-03-implementation`.
- **macOS / Linux:** `cd path/to/learn-ml/01-matrix/01-03-implementation`

### 3. Run an example

```bash
python 01-03-01-what-is-a-matrix.py
python 01-03-02-two-lines-intersect.py
python 01-03-03-matrix-operations-1.py
python 01-03-04-matrix-operations-2.py
python 01-03-05-eigenvalues-eigenvectors.py
python 01-03-06-singular-value-decomposition.py
```

Example 2 also opens a window with the plot and saves it as `two-lines.png` in this folder. Close the window to end the program.

### NumPy in one minute

| Maths | NumPy | Note |
|-------|-------|------|
| matrix `A` | `np.array([[1, 2], [3, 4]])` | a list of rows |
| size M x N | `A.shape` | `(rows, columns)` |
| element `a_ij` | `A[i-1, j-1]` | **Python counts from 0**, so `a_12` is `A[0, 1]` |
| row `i` / column `j` | `A[i-1]` / `A[:, j-1]` | |
| `A B` (row times column) | `A @ B` | `A * B` is element-by-element, not the matrix product |
| `Aᵀ` | `A.T` | |
| `I` | `np.eye(n)` | |
| `det(A)`, `A⁻¹` | `np.linalg.det(A)`, `np.linalg.inv(A)` | |
| solve `A v = b` | `np.linalg.solve(A, b)` | better than `inv(A) @ b` |

---

## 1. What is a matrix

Theory: [What is a matrix?](../01-01-theory/01-01-01-what-is-a-matrix.md)

```python
A = np.array([[1, 2, 3],
              [4, 5, 6]])
A.shape      # (2, 3)  -> (rows, columns)
A[0, 1]      # 2       -> a_12 in maths
A[:, 1]      # [2 5]   -> the whole 2nd column
A.T          # 3 x 2 transpose
```

**Run it**

```bash
python 01-03-01-what-is-a-matrix.py
```

Expected output (start and end):

```text
A =
[[1 2 3]
 [4 5 6]]
shape (rows, columns): (2, 3)
A is 2 x 3, so it holds 6 numbers
a_12 (row 1, col 2 in maths) = 2
a_23 (row 2, col 3 in maths) = 6
...
square @ [3, 2] = [8 1]
```

## 2. Two lines, one crossing point

Theory: [Two lines, one crossing point](../01-01-theory/01-01-02-two-lines-intersect.md) (`2x + y = 8`, `x - y = 1`)

```python
A = np.array([[2.0, 1.0],
              [1.0, -1.0]])
b = np.array([8.0, 1.0])

x, y = np.linalg.solve(A, b)      # 3.0, 2.0
np.allclose(A @ [x, y], b)        # True: plugging back in gives b
```

`np.linalg.solve` does the same elimination as the hand solution, just for any size.

**Run it**

```bash
python 01-03-02-two-lines-intersect.py
```

Expected output:

```text
A =
[[ 2.  1.]
 [ 1. -1.]]
b = [8. 1.]
det(A) = -3.0
solution: x = 3.0, y = 2.0
A @ [x, y] = [8. 1.] -> matches b: True
line 1: 2*3 + 2 = 8
line 2:   3 - 2 = 1
plot saved to two-lines.png
```

Then a window opens with the plot of the two lines.

**Try it yourself**

- Change `b` to `[5, 1]` and run again. Where do the lines cross now? (Answer: `(2, 1)`.)
- Make the lines parallel, for example `A = [[1, 1], [2, 2]]`. `np.linalg.solve` stops with `LinAlgError: Singular matrix`, which is NumPy saying `det(A) = 0`.

## 3. Matrix operations 1

Theory: [Matrix operations 1](../01-01-theory/01-01-03-matrix-operations-1.md)

Addition, subtraction, scalar multiple, `A @ B` vs `B @ A`, a shape error, and the associativity check `(A @ B) @ C == A @ (B @ C)`.

**Run it**

```bash
python 01-03-03-matrix-operations-1.py
```

Expected output (key lines):

```text
A @ B =
 [[19 22]
 [43 50]]
...
B @ A =
 [[23 34]
 [31 46]]
A @ B == B @ A ? False
...
(A @ B) @ C =
 [[ 63  22]
 [143  50]]
...
same? True
work (A B) C: 30,000
work A (B C): 6,000,000
```

## 4. Matrix operations 2

Theory: [Matrix operations 2](../01-01-theory/01-01-04-matrix-operations-2.md)

Identity with `np.eye`, transpose rules, the 2 x 2 inverse formula written as a function and compared with `np.linalg.inv`, solving the two-lines system with the inverse, and what happens with a singular matrix.

**Run it**

```bash
python 01-03-04-matrix-operations-2.py
```

Expected output (key lines):

```text
inv(A) =
 [[-2.   1. ]
 [ 1.5 -0.5]]
...
formula matches NumPy? True
...
v = inv(S) @ b = [3. 2.]
np.linalg.solve(S, b) = [3. 2.]
det(singular) = 0.0
inv(singular) fails: Singular matrix
```

## 5. Eigenvalues and eigenvectors

Theory: [Eigenvalues and eigenvectors](../01-01-theory/01-01-05-eigenvalues-eigenvectors.md)

Checks the guesses `[1, 1]` and `[1, 0]`, finds the eigenvalues as roots of the characteristic polynomial and with `np.linalg.eigh`, and rebuilds `A` and `A¹⁰` from `Q Λ Qᵀ`.
NumPy returns **unit** eigenvectors as **columns**, and may pick the opposite sign from the theory page (`-v` is just as good as `v`).

**Run it**

```bash
python 01-03-05-eigenvalues-eigenvectors.py
```

Expected output (key lines):

```text
characteristic polynomial coefficients: [ 1. -4.  3.]
its roots (the eigenvalues): [3. 1.]
eigenvalues: [1. 3.]
...
A^2 via Q Lambda^2 Q^T =
 [[5. 4.]
 [4. 5.]]
A^10 via eigenvalues matches matrix_power? True
rotation eigenvalues: [0.+1.j 0.-1.j]
```

## 6. Singular value decomposition

Theory: [Singular value decomposition](../01-01-theory/01-01-06-singular-value-decomposition.md)

Builds the SVD of `M = [[3, 0], [4, 5]]` the hand way (eigenvectors of `MᵀM`, square roots, `uᵢ = M vᵢ / σᵢ`), compares with `np.linalg.svd`, measures the ellipse, and makes the rank-1 approximation.
`np.linalg.svd` returns `U`, the singular values as a 1-D array, and **`Vᵀ`** (not `V`).

**Run it**

```bash
python 01-03-06-singular-value-decomposition.py
```

Expected output (key lines):

```text
eigenvalues of M^T M: [45.  5.]
singular values: [6.7082 2.2361]
...
det(U2), det(Vt2): -1 -1 (-1 means a mirror)
longest / shortest point on the ellipse: 6.708 / 2.236
M1 =
 [[1.5 1.5]
 [4.5 4.5]]
...
size of the error (2-norm): 2.2361 = sigma_2
```

---

**Back:** [← 01-01 Matrix theory](../01-01-theory/README.md)
