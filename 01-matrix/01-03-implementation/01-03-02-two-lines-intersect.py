"""Two linear equations in x and y = two lines. Where do they cross?

    2x +  y = 8
     x -  y = 1

In matrix form  A v = b :

    [ 2   1 ] [ x ]   [ 8 ]
    [ 1  -1 ] [ y ] = [ 1 ]

Theory: ../01-01-theory/01-01-02-two-lines-intersect.md
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# 1. Write the system as A v = b
A = np.array([[2.0, 1.0],
              [1.0, -1.0]])
b = np.array([8.0, 1.0])

print("A =")
print(A)
print("b =", b)

# 2. A unique crossing point exists only if det(A) != 0 (the lines are not parallel)
det = np.linalg.det(A)
print(f"det(A) = {det:.1f}")

# 3. Solve
x, y = np.linalg.solve(A, b)
print(f"solution: x = {x:.1f}, y = {y:.1f}")

# 4. Verify: plug back in, A v should give b again
check = A @ np.array([x, y])
print("A @ [x, y] =", check, "-> matches b:", np.allclose(check, b))
print(f"line 1: 2*{x:.0f} + {y:.0f} = {2 * x + y:.0f}")
print(f"line 2:   {x:.0f} - {y:.0f} = {x - y:.0f}")

# 5. Plot both lines (rewritten as y = ...) and mark where they meet
xs = np.linspace(-1, 6, 100)
y1 = 8 - 2 * xs        # from 2x + y = 8
y2 = xs - 1            # from  x - y = 1

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(xs, y1, label="2x + y = 8   (y = 8 - 2x)", color="tab:blue")
ax.plot(xs, y2, label="x - y = 1    (y = x - 1)", color="tab:orange")
ax.scatter([x], [y], s=80, color="black", zorder=3)
ax.annotate(f"intersection ({x:.0f}, {y:.0f})", (x, y), xytext=(x + 0.3, y + 1.2),
            arrowprops=dict(arrowstyle="->"))
ax.axhline(0, color="gray", lw=0.8)
ax.axvline(0, color="gray", lw=0.8)
ax.set_xlim(-1, 6)
ax.set_ylim(-2, 9)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Two lines, one solution")
ax.grid(alpha=0.3)
ax.legend(loc="upper right")

out = Path(__file__).parent / "two-lines.png"
fig.savefig(out, dpi=120, bbox_inches="tight")
print("plot saved to", out.name)
plt.show()   # opens a window; close it to finish
