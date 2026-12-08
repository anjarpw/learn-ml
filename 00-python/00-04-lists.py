"""Lists (Python's arrays) and the tricks that make them pleasant to use.

How to run (from a terminal in the 00-python folder):
    python 00-04-lists.py
(On Windows use `py 00-04-lists.py` if `python` is not found.)
"""

nums = [10, 20, 30, 40, 50]

# --- indexing and slicing: list[start:stop:step] ---------------------
print(nums[0], nums[-1])      # first, last        -> 10 50
print(nums[1:3])              # index 1 up to 3    -> [20, 30]
print(nums[:2], nums[3:])     # first two, rest    -> [10, 20] [40, 50]
print(nums[::2])              # every second item  -> [10, 30, 50]
print(nums[::-1])             # reversed copy

# --- changing a list --------------------------------------------------
nums.append(60)               # add to the end
nums.insert(0, 5)             # add at a position
nums.remove(30)               # remove by value
last = nums.pop()             # remove and return the last item
print(nums, "popped", last, "length", len(nums))
print(30 in nums, nums.index(40))

# --- iterating --------------------------------------------------------
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# enumerate gives you the index and the item together
for i, fruit in enumerate(fruits, start=1):
    print(i, fruit)

# zip walks several lists side by side
prices = [1.2, 0.5, 3.0]
for fruit, price in zip(fruits, prices):
    print(f"{fruit:>7}: ${price:.2f}")

# --- list comprehensions: build a list in one line --------------------
squares = [n * n for n in range(1, 6)]
evens = [n for n in range(10) if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in range(4)]
print(squares, evens, labels)

# Nested comprehension: flatten a 2D list (a "matrix")
matrix = [[1, 2, 3], [4, 5, 6]]
print([x for row in matrix for x in row])
print([list(col) for col in zip(*matrix)])   # transpose

# --- sorting and built-in helpers ------------------------------------
words = ["pear", "fig", "banana", "kiwi"]
print(sorted(words), sorted(words, key=len, reverse=True))
print(sum(squares), min(squares), max(squares))
print(any(n > 20 for n in squares), all(n > 0 for n in squares))

# --- unpacking --------------------------------------------------------
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)    # 1 [2, 3, 4] 5

# --- other collections at a glance -----------------------------------
point = (3, 4)                          # tuple: fixed, cannot change
ages = {"Ada": 36, "Alan": 41}          # dict: key -> value
ages["Grace"] = 85
unique = set([1, 2, 2, 3, 3, 3])        # set: unique items only
print(point, ages, unique)
print({name: age for name, age in ages.items() if age > 40})  # dict comprehension
