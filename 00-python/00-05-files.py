"""Reading and writing files with the standard library: open, pathlib, csv, json.

How to run (from a terminal in the 00-python folder):
    python 00-05-files.py
(On Windows use `py 00-05-files.py` if `python` is not found.)
Files are written to the 00-python/output/ folder.
"""

import csv
import json
from pathlib import Path

# Put all output in an "output" folder next to this script
out_dir = Path(__file__).parent / "output"
out_dir.mkdir(exist_ok=True)

# --- plain text: write, append, read ---------------------------------
notes = out_dir / "notes.txt"
with open(notes, "w", encoding="utf-8") as f:     # "w" = write (overwrite)
    f.write("first line\n")
    f.write("second line\n")

with open(notes, "a", encoding="utf-8") as f:     # "a" = append
    f.write("third line\n")

with open(notes, encoding="utf-8") as f:          # default mode is "r" = read
    content = f.read()                            # the whole file as one string
print(content)

with open(notes, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):    # one line at a time
        print(number, line.strip())

# pathlib shortcuts for small files
(out_dir / "hello.txt").write_text("Hello from pathlib\n", encoding="utf-8")
print((out_dir / "hello.txt").read_text(encoding="utf-8").strip())
print("Files in output:", sorted(p.name for p in out_dir.iterdir()))

# --- CSV: rows of comma-separated values ------------------------------
rows = [["name", "score"], ["Ada", 95], ["Alan", 88]]
table = out_dir / "scores.csv"
with open(table, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open(table, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):                 # each row becomes a dict
        print(row["name"], "scored", int(row["score"]))

# --- JSON: save and load Python dicts and lists -----------------------
settings = {"learning_rate": 0.01, "epochs": 10, "layers": [64, 32]}
config = out_dir / "config.json"
with open(config, "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=2)

with open(config, encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["layers"], loaded == settings)

# --- missing files ----------------------------------------------------
try:
    open(out_dir / "does-not-exist.txt", encoding="utf-8")
except FileNotFoundError as error:
    print("Could not open:", Path(error.filename).name)
