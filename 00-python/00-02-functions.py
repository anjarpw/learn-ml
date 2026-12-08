"""Functions: def, return, default values, *args/**kwargs, lambda.

How to run (from a terminal in the 00-python folder):
    python 00-02-functions.py
(On Windows use `py 00-02-functions.py` if `python` is not found.)
"""


def greet(name):
    """Return a greeting. The text in triple quotes is a docstring."""
    return f"Hello, {name}!"


def power(base, exponent=2):
    """exponent has a default value, so it can be left out."""
    return base ** exponent


def min_max(numbers):
    """A function can return several values as a tuple."""
    return min(numbers), max(numbers)


def total(*args, **kwargs):
    """*args collects extra positional values, **kwargs collects named ones."""
    scale = kwargs.get("scale", 1)
    return sum(args) * scale


print(greet("Ada"))
print(power(3), power(2, 10), power(base=5, exponent=3))

low, high = min_max([4, 8, 15, 16, 23, 42])   # unpack the tuple
print("low:", low, "high:", high)

print(total(1, 2, 3))            # 6
print(total(1, 2, 3, scale=10))  # 60

# lambda: a tiny one-line function, handy as an argument
square = lambda x: x * x
print(square(9))
print(sorted(["banana", "kiwi", "apple"], key=lambda word: len(word)))

# Functions are values too: you can pass them around
def apply_twice(func, value):
    return func(func(value))

print(apply_twice(square, 3))    # (3*3)*(3*3) = 81
