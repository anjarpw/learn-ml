# Python Basics

A quick tour of what Python can do, from a one-line program up to managing resources safely.
Each topic has a small example you can run and change.

## Summary

| # | Topic | What you learn | Example |
|---|-------|----------------|---------|
| 1 | Hello World | `print`, variables, basic types, f-strings, arithmetic | [00-01-hello-world.py](00-01-hello-world.py) |
| 2 | Functions | `def`, `return`, default arguments, `*args`/`**kwargs`, `lambda` | [00-02-functions.py](00-02-functions.py) |
| 3 | Control flow | `if`/`elif`/`else`, `for` and `while` loops, `break`/`continue`, `match`/`case` (switch) | [00-03-control-flow.py](00-03-control-flow.py) |
| 4 | Lists (arrays) | indexing, slicing, iterating, `enumerate`, `zip`, comprehensions, sorting, unpacking | [00-04-lists.py](00-04-lists.py) |
| 5 | Reading and writing files | `open`, `pathlib`, `csv`, `json`, handling a missing file | [00-05-files.py](00-05-files.py) |
| 6 | The `with` statement | automatic clean-up, writing your own context manager | [00-06-with-statement.py](00-06-with-statement.py) |

## How to run

### 1. Check that Python is installed

Open a terminal and run:

```bash
python --version
```

You should see `Python 3.10` or newer (`match`/`case` in example 3 needs 3.10+).
On Windows, if `python` is not found or opens the Microsoft Store, try the launcher instead:

```bash
py --version
```

If that works, use `py` wherever this guide says `python`. If neither works, install Python from https://www.python.org/downloads/ and tick **"Add python.exe to PATH"** during setup.

### 2. Open a terminal in this folder

- **Windows, File Explorer:** open `learn-ml\00-python`, click the address bar, type `cmd` and press Enter. (Or right-click empty space in the folder and choose **Open in Terminal**.)
- **Windows, any terminal:** `cd C:\Users\anjar\works\projects\learn-ml\00-python`
- **VS Code:** open the `learn-ml` folder, then **Terminal > New Terminal** and run `cd 00-python`.
- **macOS / Linux:** `cd path/to/learn-ml/00-python`

### 3. Run an example

```bash
python 00-01-hello-world.py
```

The output prints straight in the terminal. Every topic below has its own **Run it** box with the exact command and the first lines you should see. In VS Code you can also open a file and press the ▶ (Run Python File) button at the top right.

To run all six in order (Windows PowerShell):

```powershell
Get-ChildItem 00-*.py | ForEach-Object { python $_.Name }
```

### Where files are written

Examples 5 and 6 create a folder `00-python\output\` and write `notes.txt`, `hello.txt`, `scores.csv`, `config.json`, `with-demo.txt` and `copy.txt` there. Running them again simply overwrites those files. Git ignores the folder, and you can delete it any time.

---

## 1. Hello World

Python runs top to bottom. No `main` function, no semicolons, no type declarations.

```python
print("Hello, World!")
name, age = "Ada", 36
print(f"{name} is {age} years old")   # f-string: values inside {}
```

Core types: `str`, `int`, `float`, `bool`. Note that `7 / 2` is `3.5`, while `7 // 2` is `3`.

**Run it**

```bash
python 00-01-hello-world.py
```

Expected output (start):

```text
Hello, World!
<class 'str'> <class 'int'> <class 'float'> <class 'bool'>
Ada is 36 years old and 1.65 m tall.
7 + 2  = 9
...
```

## 2. Functions

Functions bundle code you want to reuse. Indentation (4 spaces) marks the body.

```python
def power(base, exponent=2):          # default value
    return base ** exponent

power(3)          # 9
power(2, 10)      # 1024
```

A function can return several values as a tuple, accept any number of arguments with `*args` and `**kwargs`, and small throwaway functions can be written as `lambda x: x * x`.

**Run it**

```bash
python 00-02-functions.py
```

Expected output (start):

```text
Hello, Ada!
9 1024 125
low: 4 high: 42
...
```

## 3. Control flow: conditions, loops, switch

```python
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"

for n in range(1, 6):     # 1..5
    print(n)

while countdown > 0:
    countdown -= 1
```

`break` leaves a loop, `continue` skips to the next round. Python's switch is `match`/`case`, which can also pull values out of the thing it matches:

```python
match command.split():
    case ["quit"]:
        ...
    case ["go", direction]:      # captures the second word
        ...
    case _:                      # default
        ...
```

**Run it**

```bash
python 00-03-control-flow.py
```

Expected output (start):

```text
Grade: B
pass
Nice day for a walk
1 squared is 1
...
'go north'   -> Walking north
...
```

## 4. Lists and the fancy operations

A list is Python's everyday array: ordered, and it can grow and shrink.

```python
nums = [10, 20, 30, 40, 50]
nums[0], nums[-1]       # first, last
nums[1:3]               # [20, 30]   slicing is [start:stop:step]
nums[::-1]              # reversed

for i, x in enumerate(nums):            # index and value
    ...
for name, price in zip(names, prices):  # two lists side by side
    ...

squares = [n * n for n in range(5)]            # comprehension
evens = [n for n in range(10) if n % 2 == 0]   # with a filter
first, *rest = nums                            # unpacking
```

The example also shows `sorted(..., key=...)`, `sum`/`min`/`max`/`any`/`all`, transposing with `zip(*matrix)`, and a glance at tuples, dicts and sets.

**Run it**

```bash
python 00-04-lists.py
```

Expected output (start):

```text
10 50
[20, 30]
[10, 20] [40, 50]
[10, 30, 50]
...
```

## 5. Reading and writing files

The standard library covers the common formats with no installs.

```python
with open("notes.txt", "w", encoding="utf-8") as f:   # "w" write, "a" append, "r" read
    f.write("hello\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

| Need | Use |
|------|-----|
| Plain text | `open()`, or `Path.read_text()` / `Path.write_text()` |
| Paths and folders | `pathlib.Path` |
| Spreadsheet-like rows | `csv.writer`, `csv.DictReader` |
| Settings and structured data | `json.dump`, `json.load` |

Always pass `encoding="utf-8"` so the code behaves the same on Windows, macOS and Linux.

**Run it**

```bash
python 00-05-files.py
```

Expected output (start):

```text
first line
second line
third line
...
Ada scored 95
Alan scored 88
[64, 32] True
Could not open: does-not-exist.txt
```

After it runs, look inside `00-python\output\` to see the files it created.

## 6. The `with` statement

`with` sets something up, runs your block, and always cleans up afterwards, even if an error happens. That is why it is the normal way to open files.

```python
with open(path) as f:
    data = f.read()
# f is closed here
```

You can write your own with a class (`__enter__` and `__exit__`) or, more simply, with `@contextmanager`:

```python
from contextlib import contextmanager

@contextmanager
def announce(task):
    print("start", task)
    try:
        yield                 # your with-block runs here
    finally:
        print("end", task)    # always runs
```

The example builds a small `Timer` that measures how long a block takes.

**Run it**

```bash
python 00-06-with-statement.py
```

Expected output (start):

```text
closed after the block? True
...
block took 0.0057 s      (the time varies)
...
caught: something went wrong
```

It writes `with-demo.txt` and `copy.txt` into `00-python\output\`.
