# Eigenvalues and Eigenvectors

**Back:** [← Matrix operations 2](01-01-04-matrix-operations-2.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#5-eigenvalues-and-eigenvectors)

## 1. The idea

A square matrix `A` moves vectors around: multiply a vector by `A` and it usually **turns** to a new direction and changes length.
A few special vectors **do not turn**. `A` only stretches (or shrinks, or flips) them. Those are the **eigenvectors**, and the stretch factor is the **eigenvalue** `λ` (lambda):

```text
A v = λ v        v ≠ 0
```

*Where:*
- `A`: a square matrix (it maps a vector to a vector of the same length).
- `v`: an **eigenvector**, a non-zero vector whose direction A does not change.
- `λ` (lambda): the **eigenvalue**, the factor by which A stretches `v`. *Reading:* `λ > 1` stretches, `0 < λ < 1` shrinks, `λ < 0` flips the direction, `λ = 0` squashes `v` to zero (then A has no inverse).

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

*Where:*
- `I`: the identity matrix ([Matrix operations 2](01-01-04-matrix-operations-2.md#1-the-identity-matrix-i)); `λI` has λ on the diagonal.
- `det`: the determinant ([Two lines, one crossing point](01-01-02-two-lines-intersect.md#step-4-when-is-there-exactly-one-answer-the-determinant)); it is 0 exactly when the matrix squashes some non-zero vector to 0.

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

*Where:*
- trace: the sum of the diagonal entries of A (2 + 2 here).
- determinant: `a·d − b·c` for a 2 x 2 matrix. Because it equals the product of the eigenvalues, a zero eigenvalue means `det = 0`: no inverse.

## 6. Eigen-decomposition: A = Q Λ Q⁻¹

Put the eigenvectors as **columns** of `Q` and the eigenvalues on the diagonal of `Λ` (capital lambda), in the same order:

```text
           [ 1   1 ]          [ 3  0 ]
Q = (1/√2) [ 1  -1 ]      Λ = [ 0  1 ]

A = Q Λ Q⁻¹
```

*Where:*
- `Q`: the eigenvectors as columns.
- `Λ` (capital lambda): a diagonal matrix with the eigenvalues, in the same order as the columns of Q.
- `Q⁻¹`: the inverse of Q ([Matrix operations 2](01-01-04-matrix-operations-2.md)).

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

*Where:*
- `n`: the power, how many times A is applied.
- `Qᵀ`: Q transposed; equal to `Q⁻¹` for a symmetric A. *Reading:* after many steps the direction with the **largest** `|λ|` dominates: if it is above 1, `Aⁿ v` grows without limit; if all `|λ| < 1`, it dies out.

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

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| eigenvalue `λ` | how much A stretches along its eigenvector | (`\|λ\| < 1`) that direction shrinks; `λ = 0` it is squashed | (`\|λ\| > 1`) that direction grows | 1 (no change) and the other eigenvalues |
| largest `\|λ\|` | what happens after many steps `Aⁿ v` | below 1: everything dies out | above 1: blows up | 1 |
| eigenvalues of a covariance matrix (PCA) | the variance of the data along each eigenvector | that direction is almost flat: it can be dropped | the data spread most this way | their sum: each `λ` divided by the sum is the share of variance explained |
| eigenvector `v` | a direction A keeps | | | its length does not matter, only its direction |

## 8. Where eigenvectors show up in machine learning

- **PCA (principal component analysis):** the eigenvectors of a dataset's covariance matrix are the directions in which the data spreads most; the eigenvalues say how much.
- **Stability:** repeated multiplication `Aⁿ v` grows or dies out depending on whether the eigenvalues are bigger or smaller than 1 (important in recurrent networks and in convergence of training).
- **PageRank and graphs:** the ranking is the eigenvector with `λ = 1` of the link matrix.

---

**Back:** [← Matrix operations 2](01-01-04-matrix-operations-2.md) · **Next:** [Singular value decomposition →](01-01-06-singular-value-decomposition.md)
