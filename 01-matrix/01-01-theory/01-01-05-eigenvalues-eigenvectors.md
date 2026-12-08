# Eigenvalues and Eigenvectors

**Back:** [← Matrix operations 2](01-01-04-matrix-operations-2.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#5-eigenvalues-and-eigenvectors)

## 1. The idea

A square matrix `A` moves vectors around: multiply a vector by `A` and it usually **turns** to a new direction and changes length.
A few special vectors **do not turn**. `A` only stretches (or shrinks, or flips) them. Those are the **eigenvectors**, and the stretch factor is the **eigenvalue** `λ` (lambda):

```text
A v = λ v        v ≠ 0
```

"Eigen" is German for "own": each eigenvector stays on its own line.

Example matrix for this page:

```text
    [ 2  1 ]
A = [ 1  2 ]
```

![Eigenvectors keep their direction; other vectors turn](images/eigen.png)

Before and after multiplying by `A`: the unit circle becomes an ellipse. `v₁` stays on its dashed line and gets 3 times longer, `v₂` stays on its line with the same length, and `x = (1, 0)` turns to `(2, 1)`.

## 2. Check a guess first

Try `v = [1 ; 1]`:

```text
[ 2  1 ] [ 1 ]   [ 2·1 + 1·1 ]   [ 3 ]       [ 1 ]
[ 1  2 ] [ 1 ] = [ 1·1 + 2·1 ] = [ 3 ] = 3 · [ 1 ]
```

Same direction, 3 times longer: eigenvector with `λ = 3`.

Try `x = [1 ; 0]`:

```text
[ 2  1 ] [ 1 ]   [ 2 ]
[ 1  2 ] [ 0 ] = [ 1 ]
```

`(2, 1)` is not a multiple of `(1, 0)`, so `x` turned: **not** an eigenvector.

## 3. Finding eigenvalues: the characteristic equation

Move everything to one side, using `λ v = λ I v`:

```text
A v = λ v   ->   A v - λ I v = 0   ->   (A - λI) v = 0
```

We need a **non-zero** `v` that `(A - λI)` sends to zero. That only happens when `(A - λI)` squashes the plane, which means it has no inverse:

```text
det(A - λI) = 0
```

For our `A`:

```text
          [ 2-λ   1  ]
A - λI =  [  1   2-λ ]

det(A - λI) = (2-λ)(2-λ) - 1·1
            = λ² - 4λ + 4 - 1
            = λ² - 4λ + 3
            = (λ - 1)(λ - 3) = 0
```

So the eigenvalues are **`λ₁ = 3`** and **`λ₂ = 1`**.

## 4. Finding eigenvectors: plug each λ back in

**λ = 3:**

```text
         [ -1   1 ] [ x ]   [ 0 ]
A - 3I = [  1  -1 ] [ y ] = [ 0 ]     ->  -x + y = 0  ->  y = x
```

Any vector with `y = x` works. Pick `v₁ = [1 ; 1]`.

**λ = 1:**

```text
         [ 1  1 ] [ x ]   [ 0 ]
A - 1I = [ 1  1 ] [ y ] = [ 0 ]       ->  x + y = 0  ->  y = -x
```

Pick `v₂ = [1 ; -1]`. Check: `A v₂ = [2-1 ; 1-2] = [1 ; -1] = 1 · v₂` ✓.

An eigenvector is really a whole **direction**: `2v₁`, `-v₁` or `0.5v₁` are eigenvectors too.
It is common to scale them to length 1 (**unit** eigenvectors) by dividing by the length `√(1² + 1²) = √2`:

```text
v₁ = (1/√2) [ 1 ; 1 ]  ≈ [ 0.707 ;  0.707 ]
v₂ = (1/√2) [ 1 ; -1 ] ≈ [ 0.707 ; -0.707 ]
```

## 5. Two quick checks

```text
sum of eigenvalues     = trace (sum of the diagonal)   3 + 1 = 4 = 2 + 2  ✓
product of eigenvalues = determinant                   3 · 1 = 3 = 2·2 - 1·1  ✓
```

## 6. Eigen-decomposition: A = Q Λ Q⁻¹

Put the eigenvectors as **columns** of `Q` and the eigenvalues on the diagonal of `Λ` (capital lambda), in the same order:

```text
           [ 1   1 ]          [ 3  0 ]
Q = (1/√2) [ 1  -1 ]      Λ = [ 0  1 ]

A = Q Λ Q⁻¹
```

Read right to left: `Q⁻¹` describes a vector in eigenvector directions, `Λ` stretches each direction by its own `λ`, `Q` goes back.

For a **symmetric** matrix (like this `A`) the eigenvectors are perpendicular, so `Q` is a rotation or mirror and `Q⁻¹ = Qᵀ`:

```text
A = Q Λ Qᵀ
```

### Why it helps: powers become easy

```text
A² = (Q Λ Qᵀ)(Q Λ Qᵀ) = Q Λ (QᵀQ) Λ Qᵀ = Q Λ² Qᵀ          (QᵀQ = I)
Aⁿ = Q Λⁿ Qᵀ                 Λⁿ = [ 3ⁿ  0 ; 0  1ⁿ ]
```

Check `n = 2` by hand:

```text
                 [ 1   1 ] [ 9  0 ] [ 1   1 ]         [ 9   1 ] [ 1   1 ]         [ 10   8 ]   [ 5  4 ]
Q Λ² Qᵀ  = (1/2) [ 1  -1 ] [ 0  1 ] [ 1  -1 ] = (1/2) [ 9  -1 ] [ 1  -1 ] = (1/2) [  8  10 ] = [ 4  5 ]

      [ 2  1 ] [ 2  1 ]   [ 4+1  2+2 ]   [ 5  4 ]
A A = [ 1  2 ] [ 1  2 ] = [ 2+2  1+4 ] = [ 4  5 ]   ✓
```

`A¹⁰` this way is just `3¹⁰` and `1¹⁰` on the diagonal, instead of nine matrix multiplications.

## 7. Not every matrix has real eigenvectors

A 90° rotation turns **every** vector, so no direction stays put:

```text
    [ 0  -1 ]
R = [ 1   0 ]     det(R - λI) = λ·λ - (-1)·1 = λ² + 1 = 0   ->  λ = ±i
```

The eigenvalues are complex numbers: no real eigenvector exists.

## 8. Where eigenvectors show up in machine learning

- **PCA (principal component analysis):** the eigenvectors of a dataset's covariance matrix are the directions in which the data spreads most; the eigenvalues say how much.
- **Stability:** repeated multiplication `Aⁿ v` grows or dies out depending on whether the eigenvalues are bigger or smaller than 1 (important in recurrent networks and in convergence of training).
- **PageRank and graphs:** the ranking is the eigenvector with `λ = 1` of the link matrix.

---

**Back:** [← Matrix operations 2](01-01-04-matrix-operations-2.md) · **Next:** [Singular value decomposition →](01-01-06-singular-value-decomposition.md)
