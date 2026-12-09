# Matrix Operations 1: Addition, Subtraction, Multiplication

**Back:** [← Two lines, one crossing point](01-01-02-two-lines-intersect.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#3-matrix-operations-1)

All examples on this page use these two 2 x 2 matrices:

```text
    [ 1  2 ]        [ 5  6 ]
A = [ 3  4 ]    B = [ 7  8 ]
```

## 1. Addition and subtraction

Add (or subtract) the elements in the **same position**. Both matrices must have the **same size**.

```text
        [ 1+5  2+6 ]   [  6   8 ]
A + B = [ 3+7  4+8 ] = [ 10  12 ]

        [ 1-5  2-6 ]   [ -4  -4 ]
A - B = [ 3-7  4-8 ] = [ -4  -4 ]
```

Rules (same as ordinary numbers):

- `A + B = B + A` (order does not matter)
- `(A + B) + C = A + (B + C)`
- A 2 x 2 matrix plus a 2 x 3 matrix is **not defined**.

## 2. Multiplying by a single number (scalar)

Multiply **every** element:

```text
      [ 3·1  3·2 ]   [ 3   6 ]
3 A = [ 3·3  3·4 ] = [ 9  12 ]
```

## 3. Matrix multiplication

### The rule: row times column

Element `(i, j)` of `A B` is **row `i` of A** times **column `j` of B**, multiplied pair by pair and added up:

```text
(A B)_ij = a_i1·b_1j + a_i2·b_2j + ... + a_in·b_nj
```

*Where:*
- `(A B)_ij`: the entry in row `i`, column `j` of the product.
- `a_ik`: entry of A in row `i`, column `k`; `b_kj`: entry of B in row `k`, column `j` ([What is a matrix?](01-01-01-what-is-a-matrix.md#3-entries-a_ij)).
- `n`: the **inner** size: the number of columns of A, which must equal the number of rows of B.

**Why row times column?** A matrix is a way to move a vector ([What is a matrix?](01-01-01-what-is-a-matrix.md#7-matrix-times-vector)). `A B` is defined so that multiplying by `A B` is the same as moving the vector with `B` first and then with `A`: `(A B) v = A (B v)`. Working that out for every entry gives exactly the row-times-column rule. Each entry is a **dot product**: it is large when row `i` of A and column `j` of B have large numbers in the same places, near 0 when they cancel out.

For our A and B:

```text
      [ 1·5 + 2·7    1·6 + 2·8 ]   [ 19  22 ]
A B = [ 3·5 + 4·7    3·6 + 4·8 ] = [ 43  50 ]
```

Walk through one element: `(A B)_21` uses row 2 of A `[3 4]` and column 1 of B `[5 7]`, so `3·5 + 4·7 = 15 + 28 = 43`.

### Sizes must fit

| Matrix | Size (rows x columns) | Note |
|--------|-----------------------|------|
| A | m x **n** | its column count **n** ... |
| B | **n** x p | ... must equal this row count **n** |
| A B | m x p | the outer numbers m and p give the size of the result |

The **inner** numbers must be equal; the **outer** numbers give the size of the result.

Example with different sizes, a 2 x 3 times a 3 x 2:

```text
[ 1  2  3 ]   [ 1  0 ]   [ 1·1 + 2·2 + 3·0   1·0 + 2·1 + 3·1 ]   [  5   5 ]
[ 4  5  6 ] · [ 2  1 ] = [ 4·1 + 5·2 + 6·0   4·0 + 5·1 + 6·1 ] = [ 14  11 ]
              [ 0  1 ]
   2 x 3        3 x 2                                               2 x 2
```

A 3 x 2 times a 3 x 2 is **not defined**: the inner numbers are 2 and 3.

### Order matters: A B ≠ B A

```text
      [ 5·1 + 6·3    5·2 + 6·4 ]   [ 23  34 ]
B A = [ 7·1 + 8·3    7·2 + 8·4 ] = [ 31  46 ]
```

`B A` is not `A B` (`[19 22 ; 43 50]`). Matrix multiplication is **not commutative**.
With non-square matrices it is even worse: `A B` can exist while `B A` does not exist at all.

### Not the same as element-by-element

Multiplying matching positions, `[1·5 2·6 ; 3·7 4·8] = [5 12 ; 21 32]`, is a different operation (the element-wise or Hadamard product, written `A ⊙ B`).
When this guide writes `A B` it always means row-times-column.

## 4. Associativity: A B C = (A B) C = A (B C)

Order of the **matrices** matters, but the order of **doing the multiplications** does not.
You may multiply the left pair first or the right pair first and get the same answer.

Take a third matrix:

```text
    [ 1  0 ]
C = [ 2  1 ]
```

**Left first, (A B) C:**

```text
            [ 19  22 ] [ 1  0 ]   [ 19·1 + 22·2   19·0 + 22·1 ]   [  63  22 ]
(A B) C  =  [ 43  50 ] [ 2  1 ] = [ 43·1 + 50·2   43·0 + 50·1 ] = [ 143  50 ]
```

**Right first, A (B C):**

```text
        [ 5  6 ] [ 1  0 ]   [ 5·1 + 6·2   5·0 + 6·1 ]   [ 17  6 ]
B C  =  [ 7  8 ] [ 2  1 ] = [ 7·1 + 8·2   7·0 + 8·1 ] = [ 23  8 ]

            [ 1  2 ] [ 17  6 ]   [ 1·17 + 2·23   1·6 + 2·8 ]   [  63  22 ]
A (B C)  =  [ 3  4 ] [ 23  8 ] = [ 3·17 + 4·23   3·6 + 4·8 ] = [ 143  50 ]
```

Both give `[63 22 ; 143 50]`. So the brackets can be dropped and we just write `A B C`.

### Sizes in a chain

```text
  A       B       C        A B C
(m x n) (n x o) (o x p) = (m x p)
```

*Where:*
- `m, n, o, p`: the sizes (rows x columns) of A, B and C. Each inner pair (`n` and `n`, `o` and `o`) must match; the result is m x p.

Each neighbouring pair must match; the result takes the first and last numbers.

### Same answer, different amount of work

The bracket choice does not change the answer, but it can change the **number of multiplications** a lot.
Multiplying an `(m x n)` by an `(n x p)` matrix costs `m·n·p` multiplications. (`m·p` entries in the result, each a sum of `n` products.) With A 10 x 1000, B 1000 x 2, C 2 x 500:

| Order | Work |
|-------|------|
| `(A B) C` | `10·1000·2 + 10·2·500 = 20,000 + 10,000 = 30,000` |
| `A (B C)` | `1000·2·500 + 10·1000·500 = 1,000,000 + 5,000,000 = 6,000,000` |

Same result, 200 times more work the second way. Libraries pick a good order for long chains.

## 5. One more rule: distributive

```text
A (B + C) = A B + A C        (A + B) C = A C + B C
```

Keep the left/right sides as written, because `A B ≠ B A`.

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| inner sizes (`n` and `n`) | decide whether `A B` exists | | | each other: they must be equal |
| outer sizes (`m`, `p`) | the size of the result | | | the shape you expect, e.g. one row per example |
| entry `(A B)_ij` | how strongly row `i` of A and column `j` of B line up | they cancel out | they line up strongly | the other entries of the same row |
| cost `m·n·p` | how much work a product is | quick | slow; choose the bracket order with the smallest total | the other bracket orders of a chain |

## Summary

| Operation | Needs | Commutative? |
|-----------|-------|--------------|
| `A + B`, `A - B` | same size | yes, `A + B = B + A` |
| `k A` | any size | yes |
| `A B` | columns of A = rows of B | **no**, `A B ≠ B A` in general |
| `(A B) C = A (B C)` | sizes chain | associativity always holds |

---

**Back:** [← Two lines, one crossing point](01-01-02-two-lines-intersect.md) · **Next:** [Matrix operations 2: identity, inverse, transpose →](01-01-04-matrix-operations-2.md)
