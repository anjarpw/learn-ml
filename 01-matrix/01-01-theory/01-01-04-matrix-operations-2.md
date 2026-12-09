# Matrix Operations 2: Identity, Transpose, Inverse

**Back:** [← Matrix operations 1](01-01-03-matrix-operations-1.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#4-matrix-operations-2)

Same example matrix as before:

```text
    [ 1  2 ]
A = [ 3  4 ]
```

## 1. The identity matrix I

The identity is the matrix version of the number **1**: ones on the diagonal (top-left to bottom-right), zeros everywhere else.

```text
     [ 1  0 ]          [ 1  0  0 ]
I₂ = [ 0  1 ]     I₃ = [ 0  1  0 ]
                       [ 0  0  1 ]
```

Multiplying by `I` changes nothing, from either side:

```text
      [ 1  2 ] [ 1  0 ]   [ 1·1 + 2·0   1·0 + 2·1 ]   [ 1  2 ]
A I = [ 3  4 ] [ 0  1 ] = [ 3·1 + 4·0   3·0 + 4·1 ] = [ 3  4 ] = A
```

```text
A I = I A = A          I v = v   for any vector v
```

*Where:*
- `I`: the identity matrix (1s on the diagonal, 0s elsewhere) of the size that fits.
- `A`: any matrix; `v`: any vector of matching length.

`I` must have the size that makes the product fit: for a 2 x 3 matrix, `I₂ · (2 x 3)` and `(2 x 3) · I₃`.

## 2. The transpose Aᵀ

Swap rows and columns: row 1 becomes column 1, row 2 becomes column 2. Element `a_ij` moves to position `(j, i)`.

```text
    [ 1  2 ]          [ 1  3 ]
A = [ 3  4 ]     Aᵀ = [ 2  4 ]

    [ 1  2  3 ]               [ 1  4 ]
B = [ 4  5  6 ]  (2 x 3)  Bᵀ = [ 2  5 ]  (3 x 2)
                               [ 3  6 ]
```

An M x N matrix becomes N x M. A column vector becomes a row vector and back.

### Rules

```text
(Aᵀ)ᵀ = A
(A + B)ᵀ = Aᵀ + Bᵀ
(k A)ᵀ = k Aᵀ
(A B)ᵀ = Bᵀ Aᵀ        <- the order flips
```

*Where:*
- `Aᵀ`: A transposed (rows become columns); `k`: any single number (scalar).

**Why does the order flip?** `A B` means "B first, then A". Transposing turns rows into columns, which reverses the direction in which the product is read, so the last matrix applied comes out first, like taking off socks and shoes in the reverse order of putting them on.

**Check the last one** with A above and `B = [5 6 ; 7 8]` from page 1, where `A B = [19 22 ; 43 50]`:

```text
         [ 19  43 ]
(A B)ᵀ = [ 22  50 ]

          [ 5  7 ] [ 1  3 ]   [ 5·1 + 7·2   5·3 + 7·4 ]   [ 19  43 ]
Bᵀ Aᵀ  =  [ 6  8 ] [ 2  4 ] = [ 6·1 + 8·2   6·3 + 8·4 ] = [ 22  50 ]  ✓
```

### Symmetric matrices

A matrix with `Sᵀ = S` is **symmetric**: it mirrors across its diagonal, like `[2 1 ; 1 2]`.
For any matrix `M`, the product `Mᵀ M` is always square and symmetric. Both facts come back in the eigenvalue and SVD pages.

### Dot product as a transpose

Two column vectors `u` and `v` of the same length: `uᵀ v` is a 1 x 1 result, the **dot product**.

```text
u = [ 1 ; 2 ], v = [ 3 ; 4 ]      uᵀ v = [ 1  2 ] [ 3 ; 4 ] = 1·3 + 2·4 = 11
```

*Where:*
- `u`, `v`: two column vectors of the same length; `uᵀ` is `u` written as a row.
- `uᵀ v`: their dot product, one number. *Reading:* positive means the vectors point in roughly the same direction, 0 means they are perpendicular, negative means roughly opposite directions; its size also grows with the lengths of the vectors.

## 3. The inverse A⁻¹

The inverse undoes `A`, the way `1/5` undoes `5`:

```text
A A⁻¹ = A⁻¹ A = I
```

Only **square** matrices can have an inverse, and only when `det(A) ≠ 0`.

### Formula for 2 x 2

```text
    [ a  b ]                  1       [  d  -b ]
A = [ c  d ]    A⁻¹  =  ---------  ·  [ -c   a ]
                         a·d - b·c
```

Swap `a` and `d`, change the sign of `b` and `c`, divide everything by the determinant.

*Where:*
- `a, b, c, d`: the entries of A (row 1: `a b`, row 2: `c d`).
- `a·d - b·c`: the determinant `det(A)` ([Two lines, one crossing point](01-01-02-two-lines-intersect.md#step-4-when-is-there-exactly-one-answer-the-determinant)).

**How to read it.** Every entry of `A⁻¹` is divided by `det(A)`. If `det(A)` is close to 0, the entries of `A⁻¹` become huge, so tiny errors in `b` turn into large errors in `v = A⁻¹ b`. If `det(A) = 0` there is nothing to divide by, and no inverse.

### Example

```text
    [ 1  2 ]
A = [ 3  4 ]     det(A) = 1·4 - 2·3 = -2

           1   [  4  -2 ]   [ -2     1   ]
A⁻¹  =  ---- · [ -3   1 ] = [ 1.5  -0.5  ]
         -2
```

**Check** `A A⁻¹ = I`:

```text
[ 1  2 ] [ -2     1  ]   [ 1·(-2) + 2·1.5    1·1 + 2·(-0.5) ]   [ 1  0 ]
[ 3  4 ] [ 1.5  -0.5 ] = [ 3·(-2) + 4·1.5    3·1 + 4·(-0.5) ] = [ 0  1 ]  ✓
```

### Solving the two-lines system with A⁻¹

From [Two lines, one crossing point](01-01-02-two-lines-intersect.md): `2x + y = 8`, `x - y = 1`.

```text
    [ 2   1 ]        [ 8 ]
A = [ 1  -1 ]    b = [ 1 ]     det(A) = 2·(-1) - 1·1 = -3

           1   [ -1  -1 ]   [ 1/3   1/3 ]
A⁻¹  =  ---- · [ -1   2 ] = [ 1/3  -2/3 ]
         -3
```

Multiply both sides of `A v = b` by `A⁻¹` on the left: `A⁻¹ A v = I v = v`, so

```text
            [ 1/3   1/3 ] [ 8 ]   [ 8/3 + 1/3 ]   [ 3 ]
v = A⁻¹ b = [ 1/3  -2/3 ] [ 1 ] = [ 8/3 - 2/3 ] = [ 2 ]
```

`x = 3`, `y = 2`, the same crossing point as by elimination.

In practice computers solve `A v = b` by elimination directly, without building `A⁻¹`: it is faster and loses less precision. The inverse is still the right way to **think** about it.

### When there is no inverse

```text
    [ 1  2 ]
S = [ 2  4 ]     det(S) = 1·4 - 2·2 = 0
```

The second row is twice the first, so `S` squashes the plane onto a line and nothing can undo that. `S` is called **singular**.

### Rules

```text
(A⁻¹)⁻¹ = A
(A B)⁻¹ = B⁻¹ A⁻¹      <- the order flips, like the transpose
(Aᵀ)⁻¹ = (A⁻¹)ᵀ
```

For bigger matrices there is no short formula; the inverse is found by elimination (Gauss-Jordan), the same steps as solving the equations by hand.

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| `det(A)` | decides whether `A⁻¹` exists and how stable it is | (near 0) `A⁻¹` has huge entries, unstable results | a well-behaved inverse | 0 |
| entries of `A⁻¹` | how strongly each result reacts to each input | | a small change in `b` causes a big change in `v` | the entries of A |
| dot product `uᵀ v` | how much two vectors point the same way | (near 0) unrelated, perpendicular | strongly aligned (negative: opposite) | the product of the two lengths: their ratio is the cosine of the angle, between −1 and 1 |

## Summary

| Name | Symbol | What it does | Exists when |
|------|--------|--------------|-------------|
| Identity | `I` | leaves everything unchanged | always (square) |
| Transpose | `Aᵀ` | swaps rows and columns | always |
| Inverse | `A⁻¹` | undoes `A`, `A A⁻¹ = I` | square and `det(A) ≠ 0` |

---

**Back:** [← Matrix operations 1](01-01-03-matrix-operations-1.md) · **Next:** [Eigenvalues and eigenvectors →](01-01-05-eigenvalues-eigenvectors.md)
