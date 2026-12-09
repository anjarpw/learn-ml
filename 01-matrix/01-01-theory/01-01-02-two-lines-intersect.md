# Two Lines, One Crossing Point: Solving A v = b by Hand

**Back:** [← What is a matrix?](01-01-01-what-is-a-matrix.md) · Python version: [01-03 Implementation](../01-03-implementation/README.md#2-two-lines-one-crossing-point)

The first big use of matrices: solving two linear equations in `x` and `y` at once.

## The problem

```text
2x +  y = 8     (line 1)
 x -  y = 1     (line 2)
```

Each equation is **linear** (only `x` and `y` to the first power, no `x²`, no `x·y`), and every linear equation in two variables draws a **straight line**.
A point `(x, y)` that satisfies **both** equations lies on **both** lines, so the answer is the point where the lines **cross**.

## Step 1: picture it (rewrite as `y = ...`)

| Line | Rewrite | Slope | Crosses the y-axis at |
|------|---------|-------|-----------------------|
| 2x + y = 8 | y = 8 - 2x | -2 (goes down) | 8 |
| x - y = 1 | y = x - 1 | +1 (goes up) | -1 |

The slopes are different, so the lines are not parallel and must cross exactly once.

![The two lines crossing at (3, 2)](images/two-lines.png)

## Step 2: solve by hand (elimination)

Add the two equations. The `y` terms cancel (`+y` and `-y`):

```text
  2x + y = 8
+  x - y = 1
-----------
  3x     = 9   ->   x = 3
```

Put `x = 3` back into line 2: `3 - y = 1`, so `y = 2`.

**Check** in both equations: `2·3 + 2 = 8` ✓ and `3 - 2 = 1` ✓. The lines meet at **(3, 2)**.

## Step 3: the same system in matrix form `A v = b`

Collect the numbers in front of `x` and `y` into a matrix **A**, the unknowns into a vector **v**, and the right-hand sides into **b**:

```text
     A          v       b
[ 2   1 ]   [ x ]   [ 8 ]
[ 1  -1 ] · [ y ] = [ 1 ]
```

*Where:*
- `A`: the coefficient matrix, the numbers in front of `x` and `y`; one row per equation, one column per unknown.
- `v = [ x ; y ]`: the unknowns we are solving for.
- `b = [ 8 ; 1 ]`: the right-hand sides, one per equation.

- **A** is 2 x 2: one row per equation, one column per unknown.
- **v** is 2 x 1: the unknowns.
- **b** is 2 x 1: the results.

Multiply out the left side ([matrix times vector](01-01-01-what-is-a-matrix.md#7-matrix-times-vector)) and you get back `2x + y` and `x - y`, the original equations.
Writing it this way scales: 3 equations in 3 unknowns, or 1,000 in 1,000, still look like `A v = b`.

## Step 4: when is there exactly one answer? The determinant

For a 2 x 2 matrix

```text
    [ a  b ]
A = [ c  d ]      det(A) = a·d - b·c
```

*Where:*
- `a, b, c, d`: the four entries of A (row 1: `a b`, row 2: `c d`). Here `b` is an entry, not the right-hand-side vector.
- `det(A)`: the **determinant**, one number that says whether A can be undone.

For our system: `det(A) = 2·(-1) - 1·1 = -3`.

- `det(A) ≠ 0`: the lines cross at **exactly one point** (our case).
- `det(A) = 0`: the lines are **parallel** (no solution) or the **same line** (infinitely many).
  Example: `x + y = 2` and `2x + 2y = 4` give `det = 1·2 - 1·2 = 0`; the second line is the first one doubled.

**How to read the size of the determinant.** Geometrically, `|det(A)|` is how much A scales areas: the unit square becomes a shape with area `|det(A)|`.

| `det(A)` | The two lines | The answer |
|---|---|---|
| far from 0 (like −3 here) | cross at a clear angle | one solution, stable: small changes in `b` move it only a little |
| close to 0 compared with the entries (like 0.001 for entries around 1) | almost parallel | one solution, but **unstable**: a tiny change in `b` moves the crossing point far away |
| exactly 0 | parallel or the same line | no solution, or infinitely many |
| negative | (the sign only says A flips orientation, like a mirror) | same rules as positive; only the size matters for solvability |

Why `a·d − b·c`? It is exactly the number you divide by when you eliminate one unknown by hand: from `a x + b y = e` and `c x + d y = f`, eliminating `y` gives `(a·d − b·c) x = e·d − b·f`. If `a·d − b·c = 0` you cannot divide, which is why there is no unique answer.

## Step 5: preview, solving with the inverse

If numbers were simple, `a·x = b` would be solved by `x = b / a`, that is `x = a⁻¹ · b`.
Matrices work the same way: `v = A⁻¹ b`, where `A⁻¹` is the **inverse** of `A`.
It exists exactly when `det(A) ≠ 0`. [Matrix operations 2](01-01-04-matrix-operations-2.md) computes `A⁻¹` for this system and gets `(3, 2)` again.

*Where:*
- `A⁻¹`: the inverse of A, the matrix that undoes A (`A⁻¹ A = I`); see [Matrix operations 2](01-01-04-matrix-operations-2.md)
- `v = A⁻¹ b`: the solution, obtained by "dividing" both sides by A.

## Reading the key numbers

| Quantity | Why we use it | Small value means | Large value means | Compare it with |
|---|---|---|---|---|
| slope of each line | shows how the lines will cross | | | the other line's slope: equal slopes mean parallel lines |
| `det(A)` | decides whether there is exactly one answer, and how stable it is | (near 0) almost parallel lines, an unstable answer | lines cross at a clear angle, a stable answer | 0 |
| solution `v = (x, y)` | the crossing point | | | plug it back into both equations to check |

## Try it yourself

- Change the right-hand sides to `2x + y = 5`, `x - y = 1`. Where do the lines cross now? (Answer: `(2, 1)`.)
- Compute `det` for `x + y = 3`, `2x + 2y = 7`. What does the result say about the two lines? (Answer: `0`, parallel, no solution.)

---

**Back:** [← What is a matrix?](01-01-01-what-is-a-matrix.md) · **Next:** [Matrix operations 1: addition, subtraction, multiplication →](01-01-03-matrix-operations-1.md)
