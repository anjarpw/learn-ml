"""Expectation case study 2: waiting times (continuous expectation, an integral).

Theory: ../02-01-theory/02-01-02-expectation.md
Worked by hand (read first): ../02-01-theory/02-01-02-expectation-examples/02-01-02-e2.md
Three densities: a bus every 10 minutes (uniform on [0, 10]), a lopsided density f(x) = 2x on [0, 1],
and a taxi that comes at random, 1 every 5 minutes on average (exponential, rate 1/5).
E[X] = integral of x f(x), Var(X) = integral of (x - mu)^2 f(x), checked with SciPy and by simulation.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import integrate

rng = np.random.default_rng(16)
cases = [
    # name, density, lower, upper, formula mean, formula var, sampler
    ("bus, uniform [0, 10]", lambda x: 0.1, 0, 10, 5.0, 100 / 12, lambda n: rng.uniform(0, 10, n)),
    ("f(x) = 2x on [0, 1]", lambda x: 2 * x, 0, 1, 2 / 3, 1 / 18, lambda n: np.sqrt(rng.uniform(0, 1, n))),
    ("taxi, exponential(1/5)", lambda x: 0.2 * np.exp(-0.2 * x), 0, np.inf, 5.0, 25.0, lambda n: rng.exponential(5, n)),
]
for name, f, a, b, m_f, v_f, sample in cases:
    area, _ = integrate.quad(f, a, b)
    mean, _ = integrate.quad(lambda x: x * f(x), a, b)
    ex2, _ = integrate.quad(lambda x: x**2 * f(x), a, b)
    var, _ = integrate.quad(lambda x: (x - mean) ** 2 * f(x), a, b)
    s = sample(200_000)
    print(f"{name}")
    print(f"  area {area:.4f} | E[X] {mean:.4f} (formula {m_f:.4f}) | E[X^2] {ex2:.4f} | "
          f"Var {var:.4f} = E[X^2]-mu^2 {ex2 - mean**2:.4f} (formula {v_f:.4f})")
    print(f"  simulated: mean {s.mean():.4f}, var {s.var(ddof=1):.4f}")

# The taxi: chance of waiting more than 10 minutes, and the median vs the mean
print(f"taxi: P(wait > 10) = e^-2 = {np.exp(-2):.4f}, median = 5 ln 2 = {5 * np.log(2):.3f} min (mean 5)")

# Plot the three densities with their means
fig, axes = plt.subplots(1, 3, figsize=(14, 3.6))
for ax, (name, f, a, b, m_f, v_f, _) in zip(axes, cases):
    hi = b if np.isfinite(b) else 30
    xs = np.linspace(a, hi, 400)
    ys = np.array([f(v) for v in xs])
    ax.fill_between(xs, ys, alpha=0.3); ax.plot(xs, ys)
    ax.axvline(m_f, c="r", label=f"E[X] = {m_f:.3g}")
    ax.axvspan(m_f - np.sqrt(v_f), m_f + np.sqrt(v_f), color="r", alpha=0.08, label="E[X] ± σ")
    ax.set_title(name); ax.legend(fontsize=8); ax.set_ylim(bottom=0)
out = Path(__file__).with_suffix(".png")
fig.tight_layout(); fig.savefig(out, dpi=120)
print("plot saved to", out.name)
