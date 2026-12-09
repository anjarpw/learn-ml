# Singular Value Decomposition (SVD)

**Back:** [← Eigenvalues and eigenvectors](01-01-05-eigenvalues-eigenvectors.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#6-singular-value-decomposition)

## 1. The idea

Eigen-decomposition needs a square matrix, and works nicely only for some of them. The **SVD** works for **every** matrix, any size M x N:

```text
M = U Σ Vᵀ

  M        U        Σ        Vᵀ
(m x n) (m x m)  (m x n)  (n x n)
```

*Where:*
- `M`: any matrix, m rows by n columns.
- `U`, `V`: orthogonal matrices (their columns are perpendicular unit vectors, so `UᵀU = I`); `Vᵀ` is V transposed ([Matrix operations 2](01-01-04-matrix-operations-2.md)).
- `Σ` (capital sigma): diagonal, holding the singular values `σ₁ ≥ σ₂ ≥ ... ≥ 0`. *Reading:* each `σᵢ` is how much M stretches along one direction; a singular value of 0 means M squashes that direction flat.

| Piece | What it is | What it does to a vector |
|-------|------------|--------------------------|
| `Vᵀ` | orthogonal matrix (`VᵀV = I`), columns `v₁, v₂, ...` | **rotate** (or mirror), no stretching |
| `Σ` | diagonal, `σ₁ ≥ σ₂ ≥ ... ≥ 0` (the **singular values**) | **stretch** along the axes |
| `U` | orthogonal matrix (`UᵀU = I`), columns `u₁, u₂, ...` | **rotate** (or mirror) again |

So every matrix, however messy, is just **rotate, stretch, rotate**.

## 2. How to compute it by hand

The trick links SVD to the previous page. `MᵀM` is always square and symmetric, so it has real eigenvalues and perpendicular eigenvectors:

```text
MᵀM = (U Σ Vᵀ)ᵀ (U Σ Vᵀ) = V Σᵀ Uᵀ U Σ Vᵀ = V (ΣᵀΣ) Vᵀ
```

That is an eigen-decomposition of `MᵀM`. So:

1. The `vᵢ` are the **eigenvectors of `MᵀM`**.
2. The singular values are the **square roots** of its eigenvalues: `σᵢ = √λᵢ`.
3. Each `uᵢ = M vᵢ / σᵢ`.

*Where:*
- `vᵢ`: column `i` of V (an input direction); `uᵢ`: column `i` of U (the matching output direction).
- `λᵢ`: the eigenvalues of `MᵀM` ([Eigenvalues and eigenvectors](01-01-05-eigenvalues-eigenvectors.md)); `σᵢ = √λᵢ`.

## 3. Worked example

```text
    [ 3  0 ]
M = [ 4  5 ]
```

**Step 1: MᵀM**

```text
        [ 3  4 ] [ 3  0 ]   [ 3·3 + 4·4   3·0 + 4·5 ]   [ 25  20 ]
MᵀM  =  [ 0  5 ] [ 4  5 ] = [ 0·3 + 5·4   0·0 + 5·5 ] = [ 20  25 ]
```

**Step 2: eigenvalues of MᵀM**

```text
det [ 25-λ   20  ] = (25-λ)² - 20² = 0   ->   25 - λ = ±20   ->   λ₁ = 45,  λ₂ = 5
    [  20   25-λ ]
```

**Step 3: eigenvectors of MᵀM** (same pattern as `[2 1 ; 1 2]` on the previous page)

```text
λ₁ = 45:  [ -20   20 ] -> y = x     v₁ = (1/√2) [  1 ; 1 ]
          [  20  -20 ]
λ₂ = 5:   [  20   20 ] -> y = -x    v₂ = (1/√2) [ -1 ; 1 ]
          [  20   20 ]
```

(`v₂` could also be `(1/√2)[1 ; -1]`. The sign is a free choice; this one makes `V` a pure rotation by 45°.)

**Step 4: singular values**

```text
σ₁ = √45 = 3√5 ≈ 6.708        σ₂ = √5 ≈ 2.236
```

**Step 5: uᵢ = M vᵢ / σᵢ**

```text
M v₁ = (1/√2) [ 3·1 + 0·1 ; 4·1 + 5·1 ] = (1/√2) [ 3 ; 9 ]
u₁   = (1/√2) [ 3 ; 9 ] / (3√5) = (1/√10) [ 1 ; 3 ]

M v₂ = (1/√2) [ 3·(-1) + 0·1 ; 4·(-1) + 5·1 ] = (1/√2) [ -3 ; 1 ]
u₂   = (1/√2) [ -3 ; 1 ] / √5 = (1/√10) [ -3 ; 1 ]
```

**Result**

```text
            [ 1  -3 ]        [ 3√5   0  ]             [  1  1 ]
U = (1/√10) [ 3   1 ]    Σ = [  0   √5  ]    Vᵀ = (1/√2) [ -1  1 ]
```

**Check** `U Σ Vᵀ = M`:

```text
                 [ 3√5  3√5 ]
Σ Vᵀ = (1/√2) ·  [ -√5   √5 ]

                      [ 1·3√5 + (-3)(-√5)   1·3√5 + (-3)·√5 ]           [ 6√5     0  ]   [ 3  0 ]
U Σ Vᵀ = (1/√20) ·    [ 3·3√5 + 1·(-√5)     3·3√5 + 1·√5    ] = (1/√20) [ 8√5   10√5 ] = [ 4  5 ]  ✓
```

(`√5 / √20 = 1/2`, so `6√5/√20 = 3`, `8√5/√20 = 4`, `10√5/√20 = 5`.)

## 4. The picture: circle -> ellipse

`Vᵀ` here rotates by −45°, `Σ` stretches the x-axis by 6.708 and the y-axis by 2.236, and `U` rotates by +71.6° (the angle of `u₁ = (1, 3)/√10`).
So `M` turns the **unit circle into an ellipse** whose half-axes have lengths `σ₁` and `σ₂`, pointing along `u₁` and `u₂`.

![SVD as rotate, stretch, rotate](images/svd.png)

Top row: the rotation choice worked out above. Bottom row: another valid choice of signs (the one NumPy happens to return), where `V` and `U` are both mirrors; the final ellipse is the same.
The black arc shows orientation: a mirror flips it, a rotation keeps it.

## 5. Low-rank approximation: keep the big parts

SVD writes `M` as a **sum of simple pieces**, each one a column times a row, sorted by importance:

```text
M = σ₁ u₁ v₁ᵀ + σ₂ u₂ v₂ᵀ + ...
```

*Where:*
- `σᵢ uᵢ vᵢᵀ`: piece `i`, a column times a row (a rank-1 matrix), weighted by its singular value. *Reading:* pieces with large `σᵢ` carry most of the matrix; pieces with tiny `σᵢ` are mostly noise and can be dropped.

Keep only the first piece:

```text
                                1      [ 1 ]              3√5   [ 1  1 ]   [ 1.5  1.5 ]
M₁ = σ₁ u₁ v₁ᵀ = 3√5 · ------------- · [ 3 ] · [ 1  1 ] = ----- · [ 3  3 ] = [ 4.5  4.5 ]
                        √10 · √2                           √20
```

The leftover is the second piece, `M - M₁ = σ₂ u₂ v₂ᵀ = [1.5 -1.5 ; -0.5 0.5]`, and its size is exactly `σ₂ ≈ 2.236`.
Throwing away the smallest singular values gives the **best** possible approximation with fewer numbers. With a 1000 x 1000 image, keeping 50 pieces stores about 10% of the numbers and usually still looks like the image.

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| singular value `σᵢ` | how much M stretches along direction `vᵢ` | that direction carries little information (often noise) | an important direction | `σ₁`, the largest |
| number of non-zero `σᵢ` (the **rank**) | how many independent directions M really has | the data are simpler than their size suggests | | the number of rows and columns |
| `σ₁ / σ_smallest` (the **condition number**) | how sensitive solving `M v = b` is to small errors | (near 1) stable | nearly singular: tiny errors are hugely amplified | 1 (perfect) |
| share kept `(σ₁² + ... + σₖ²) / (σ₁² + σ₂² + ...)` | how much of M a low-rank approximation keeps | too few pieces kept | a good approximation | the number of pieces `k` you store |

## 6. SVD and eigenvalues side by side

| | Eigen-decomposition | SVD |
|---|---------------------|-----|
| Works on | some square matrices | **every** matrix, any shape |
| Form | `A = Q Λ Q⁻¹` | `M = U Σ Vᵀ` |
| Numbers on the diagonal | eigenvalues, can be negative or complex | singular values, always real and ≥ 0 |
| Directions | one set, `Q` (not always perpendicular) | two perpendicular sets, `V` (input) and `U` (output) |
| Link | | `σᵢ² =` eigenvalues of `MᵀM` |

## 7. Where SVD shows up in machine learning

- **PCA** is usually computed with an SVD of the (centred) data matrix: the `vᵢ` are the principal directions.
- **Compression and denoising:** keep the large singular values, drop the small ones (images, word embeddings).
- **Recommender systems:** a users x movies rating table is approximated by a low-rank SVD to fill in missing ratings.
- **Pseudo-inverse and least squares:** `M⁺ = V Σ⁺ Uᵀ` solves `M v ≈ b` even when `M` is not square, which is the core of linear regression.

---

**Back:** [← Eigenvalues and eigenvectors](01-01-05-eigenvalues-eigenvectors.md) · [Matrix theory overview](README.md) · **Python:** [01-03 Implementation →](../01-03-implementation/README.md)
