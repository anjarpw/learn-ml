# What Is a Matrix?

**Back:** [← Matrix theory overview](README.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#1-what-is-a-matrix)

Everything else in this part (operations, inverses, eigenvectors, SVD) is built on the few ideas on this page.
No maths beyond multiplying and adding is needed.

## 1. A rectangle of numbers

A **matrix** is a set of numbers arranged in a rectangle: **rows** go across, **columns** go down.
It is written inside square brackets.

```text
          col 1  col 2  col 3
row 1   [   1      2      3  ]
row 2   [   4      5      6  ]
```

That is all a matrix is. What makes it useful is the agreed **rules** for combining matrices (next pages) and the many things a rectangle of numbers can stand for (section 6).

## 2. Size: M x N

The size of a matrix is always written **rows x columns**, said "M by N".

- The matrix above has **2 rows** and **3 columns**, so it is **2 x 3** and holds 2 · 3 = **6** numbers.
- Order matters: a 3 x 2 matrix is a different shape.

```text
2 x 3                  3 x 2              1 x 1
[ 1  2  3 ]            [ 1  4 ]           [ 7 ]
[ 4  5  6 ]            [ 2  5 ]
                       [ 3  6 ]
```

A handy way to remember the order: **R**ows before **C**olumns, like "RC" (or "Roman Catholic", "Remote Control").

## 3. Entries: a_ij

Each number inside a matrix is an **entry** (or **element**). Matrices get capital letters (**A**), and the entries of **A** get the small letter with two indices:

```text
a_ij = the entry in row i, column j        (row first, then column)
```

*Where:*
- `a_ij`: the number stored in row `i`, column `j` of matrix **A** (small letter of the matrix's name).
- `i`: row number, from 1 (top) to M.
- `j`: column number, from 1 (left) to N.

A general M x N matrix looks like this:

```text
    [ a_11  a_12  ...  a_1N ]
    [ a_21  a_22  ...  a_2N ]
A = [  ...   ...  ...   ... ]
    [ a_M1  a_M2  ...  a_MN ]
```

*Where:*
- `M`: number of rows. In a data matrix this is the number of examples, so it grows when you collect more data.
- `N`: number of columns. In a data matrix this is the number of features.
- `a_MN`: the entry in the last row and last column. The matrix holds M · N numbers in total.

For the 2 x 3 example:

| Entry | Row, column | Value |
|-------|-------------|-------|
| `a_11` | row 1, column 1 | 1 |
| `a_12` | row 1, column 2 | 2 |
| `a_23` | row 2, column 3 | 6 |
| `a_32` | row 3, column 2 | does not exist (there is no row 3) |

Maths counts rows and columns **from 1**. (Python counts from 0; see 01-03.)

**Equal matrices.** Two matrices are equal only if they have the **same size** and **every** entry in the same position is equal.
`[ 1 2 ]` and `[ 2 1 ]` hold the same numbers but are **not** equal.

## 4. Vectors are matrices too

A matrix with only one column or only one row is called a **vector**.

```text
column vector (3 x 1)      row vector (1 x 3)
      [ 2 ]                  [ 2  5  1 ]
  v = [ 5 ]
      [ 1 ]
```

- Vectors get small bold letters: **v**, **b**, **x**. Their entries need only one index: `v_1 = 2`, `v_2 = 5`, `v_3 = 1`.
- A vector with N entries is a list of N numbers, for example a point in space: `[ 3 ; 2 ]` is the point `(3, 2)` on a graph.
- Unless stated otherwise, "vector" means **column** vector. To save space it is often written on one line as `[ 2 ; 5 ; 1 ]` (`;` separates rows) or as a transposed row, `[ 2 5 1 ]ᵀ`.
- A **1 x 1** matrix is just a single number, called a **scalar**.

So a matrix can also be seen as **columns side by side** or as **rows stacked on top of each other**:

```text
      [ 1  2  3 ]      columns: [ 1 ; 4 ], [ 2 ; 5 ], [ 3 ; 6 ]
A  =  [ 4  5  6 ]      rows:    [ 1 2 3 ], [ 4 5 6 ]
```

## 5. Special shapes

| Name | Rule | Example |
|------|------|---------|
| **Square** | rows = columns (N x N) | `[ 2 1 ; 1 -1 ]` is 2 x 2 |
| **Zero** matrix `0` | every entry is 0 | `[ 0 0 ; 0 0 ]` |
| **Diagonal** | square, zero everywhere off the main diagonal | `[ 3 0 ; 0 5 ]` |
| **Identity** `I` | diagonal with all 1s | `[ 1 0 ; 0 1 ]` |
| **Upper triangular** | square, zeros below the diagonal | `[ 1 4 ; 0 2 ]` |
| **Lower triangular** | square, zeros above the diagonal | `[ 1 0 ; 7 2 ]` |
| **Symmetric** | square, `a_ij = a_ji` (mirror image across the diagonal) | `[ 2 1 ; 1 2 ]` |

The **main diagonal** of a square matrix is the line of entries `a_11, a_22, a_33, ...` from top-left to bottom-right:

```text
[ (2)  7   0  ]
[  1  (5)  4  ]      main diagonal: 2, 5, 9
[  3   8  (9) ]
```

The identity matrix `I` plays the role of the number 1 and gets its own section in [Matrix operations 2](01-01-04-matrix-operations-2.md).
Symmetric matrices come back in [Eigenvalues and eigenvectors](01-01-05-eigenvalues-eigenvectors.md), where they behave especially nicely.

## 6. What can a matrix stand for?

The same rectangle of numbers can mean very different things. Four common readings:

### a) A table of data

Scores of 3 students in 2 tests:

```text
            test 1  test 2
Ana       [   80      90  ]
Budi      [   70      65  ]      a 3 x 2 matrix
Citra     [   95      85  ]
```

Rows are the **things** (students), columns are the **measurements** (tests). `a_21 = 70` is Budi's score in test 1.

### b) A system of equations

The equations

```text
2x +  y = 8
 x -  y = 1
```

are described completely by the numbers in front of `x` and `y`, which form the 2 x 2 matrix `[ 2 1 ; 1 -1 ]`, plus the right-hand sides `[ 8 ; 1 ]`.
The [next page](01-01-02-two-lines-intersect.md) solves exactly this system.

### c) A transformation (a way to move points)

Multiplying a point by a matrix (section 7) moves it to a new point. Each matrix is a different "move":

| Matrix | What it does | Point `(1, 1)` goes to |
|--------|--------------|------------------------|
| `[ 2 0 ; 0 1 ]` | stretches x by 2 | `(2, 1)` |
| `[ 0 -1 ; 1 0 ]` | rotates 90° anticlockwise | `(-1, 1)` |
| `[ 1 0 ; 0 -1 ]` | mirrors in the x-axis | `(1, -1)` |

This "matrix = movement" view is the key to eigenvectors and SVD later.

### d) An image

A grayscale picture is a matrix of brightness values, one entry per pixel (0 = black, 255 = white). A tiny 3 x 3 image of a bright cross:

```text
[   0  255    0 ]
[ 255  255  255 ]
[   0  255    0 ]
```

A real photo of 1080 x 1920 pixels is a 1080 x 1920 matrix; a colour photo is three such matrices (red, green, blue).

## 7. Matrix times vector

The one operation needed already on this page. To multiply a matrix by a column vector, take each **row** of the matrix, multiply it entry by entry with the vector, and add up:

```text
[ 2   1 ] [ 3 ]   [ 2·3 + 1·2 ]   [ 8 ]
[ 1  -1 ] [ 2 ] = [ 1·3 - 1·2 ] = [ 1 ]
```

*Where:*
- `A = [ 2 1 ; 1 -1 ]`: the matrix (2 x 2).
- `v = [ 3 ; 2 ]`: the vector being multiplied; its length must equal the number of columns of A.
- `A v = [ 8 ; 1 ]`: the result, one number per row of A. Each entry is a **weighted sum** of the entries of `v`, with that row as the weights: a large entry means the row and the vector "point the same way" (large numbers in matching places), a value near 0 means they cancel out.

- The number of **columns** of the matrix must equal the **length** of the vector (2 = 2 here).
- An M x N matrix times a vector of length N gives a vector of length **M** (one number per row).

The same product read **by columns**: the vector says how much of each column to take.

```text
3 · [ 2 ]  +  2 · [  1 ]  =  [ 6 + 2 ]  =  [ 8 ]
    [ 1 ]         [ -1 ]     [ 3 - 2 ]     [ 1 ]
```

Both readings always give the same answer. The full rules for multiplying two matrices are in [Matrix operations 1](01-01-03-matrix-operations-1.md).

## 8. Why matrices matter for machine learning

### The data matrix X

A dataset is stored as a matrix **X** with **one row per example** (a sample) and **one column per feature**. Three houses with two features:

```text
         size (m²)  rooms
house 1 [   50        2  ]
house 2 [   80        3  ]      X is 3 x 2  (n = 3 samples, d = 2 features)
house 3 [  120        4  ]
```

The answers to learn (here, prices) form a vector **y** with one entry per row of X.

### Weights and predictions

A linear model gives each feature a **weight**. Collect the weights in a vector **w**, for example
"3 (thousand) per m²" and "10 (thousand) per room": `w = [ 3 ; 10 ]`.
The predictions for **all** houses at once are one matrix-vector product:

```text
          X         w        ŷ
[  50   2 ]               [  50·3 + 2·10 ]   [ 170 ]
[  80   3 ]  ·  [  3 ]  = [  80·3 + 3·10 ] = [ 270 ]
[ 120   4 ]     [ 10 ]    [ 120·3 + 4·10 ]   [ 400 ]
```

*Where:*
- `X`: the data matrix, n x d: one row per example (house), one column per feature (size, rooms).
- `w`: the weight vector, one weight per feature. A **large** weight means that feature moves the prediction a lot; a weight near 0 means the feature hardly matters; a **negative** weight means more of the feature lowers the prediction.
- `ŷ` ("y-hat"): the predictions, one per example.
- `y`: the true answers (prices), compared with `ŷ` to measure how good `w` is.
- `n`: number of examples (rows of X); `d`: number of features (columns of X, entries of w).

Training a model means finding the `w` that makes `ŷ` (predictions) close to `y` (true prices).
With 1,000,000 houses and 50 features the formula is still just `ŷ = X w`.

### Layers of a neural network

A neural network layer has a **weight matrix W**: one row per neuron, one column per input. A layer with 4 neurons reading 3 inputs has a 4 x 3 matrix W and turns a 3-vector into a 4-vector with `W x`, followed by a simple non-linear step. A deep network is many such matrices one after another.

### Speed

Computers, and GPUs especially, are built to do matrix arithmetic in bulk. Writing a problem as matrices instead of loops over single numbers is what makes training large models possible.

## 9. Summary

| Idea | Meaning |
|------|---------|
| Matrix | rectangle of numbers in rows and columns |
| Size M x N | M rows, N columns (rows first) |
| `a_ij` | entry in row i, column j, counted from 1 |
| Vector | matrix with one column (N x 1) or one row (1 x N) |
| Square, diagonal, identity, symmetric | special shapes with extra structure |
| `A v` | each row of A times v, added up; needs columns of A = length of v |
| ML | data `X` (samples x features), weights `w` or `W`, predictions `X w` |

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| size M x N | tells you which operations are allowed and how much memory and computation are needed | little data / few features | a lot of data (large M) or many features (large N) | the other matrix in an operation: sizes must fit |
| entry `a_ij` | one measurement, one coefficient or one pixel | | | the other entries in the same column (same kind of measurement) |
| entry of `A v` | a weighted sum: row of A times v | the row and the vector cancel out | the row and the vector line up | the other entries of `A v`: which rows respond most to `v` |
| weight `w_j` | how much feature `j` moves a prediction | feature `j` barely matters | feature `j` matters a lot | other weights, but only if the features are on similar scales (metres vs millimetres changes the weight) |

## Try it yourself

```text
    [ 4  0  7 ]
B = [ 1  9  2 ]
    [ 5  3  6 ]
    [ 8  2  0 ]
```

1. What is the size of **B**? (Answer: 4 x 3.)
2. Read off `b_32` and `b_13`. (Answer: 3 and 7.)
3. Which is symmetric: `[ 1 2 ; 2 5 ]` or `[ 1 2 ; 3 1 ]`? (Answer: the first one.)
4. Compute `[ 1 2 ; 0 3 ] · [ 4 ; 1 ]`. (Answer: `[ 6 ; 3 ]`.)
5. Can a 2 x 3 matrix be multiplied by a vector of length 2? (Answer: no, it needs length 3.)
6. A dataset has 200 patients and 5 measurements each. What size is X, and how long is w? (Answer: X is 200 x 5, w has 5 entries.)

---

**Back:** [← Matrix theory overview](README.md) · **Next:** [Two lines, one crossing point: solving A v = b by hand →](01-01-02-two-lines-intersect.md)
