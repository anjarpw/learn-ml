"""The with statement: set something up, use it, and always clean up.

How to run (from a terminal in the 00-python folder):
    python 00-06-with-statement.py
(On Windows use `py 00-06-with-statement.py` if `python` is not found.)
Files are written to the 00-python/output/ folder.
"""

import time
from contextlib import contextmanager
from pathlib import Path

out_dir = Path(__file__).parent / "output"
out_dir.mkdir(exist_ok=True)
path = out_dir / "with-demo.txt"

# --- Without with: you must remember to close, even after an error ---
f = open(path, "w", encoding="utf-8")
try:
    f.write("written the long way\n")
finally:
    f.close()

# --- With with: the file closes itself when the block ends -----------
with open(path, "a", encoding="utf-8") as f:
    f.write("written with 'with'\n")
print("closed after the block?", f.closed)       # True

# Several resources in one with
with open(path, encoding="utf-8") as src, open(out_dir / "copy.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read())
print((out_dir / "copy.txt").read_text(encoding="utf-8"))


# --- Your own context manager, the class way -------------------------
class Timer:
    """__enter__ runs at the start of the block, __exit__ at the end."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self                               # this is what "as t" receives

    def __exit__(self, exc_type, exc_value, traceback):
        self.seconds = time.perf_counter() - self.start
        print(f"block took {self.seconds:.4f} s")
        return False                              # False = do not hide errors


with Timer() as t:
    total = sum(n * n for n in range(100_000))
print("total:", total)


# --- Your own context manager, the short way --------------------------
@contextmanager
def announce(task):
    print(f"start: {task}")
    try:
        yield                                     # the with-block runs here
    finally:
        print(f"end:   {task}")                   # runs even if the block fails


with announce("training"):
    print("  ...working...")

# Clean-up still happens when an error is raised inside the block
try:
    with announce("risky step"):
        raise ValueError("something went wrong")
except ValueError as error:
    print("caught:", error)
