"""Hello World: printing, variables and basic types.

How to run (from a terminal in the 00-python folder):
    python 00-01-hello-world.py
(On Windows use `py 00-01-hello-world.py` if `python` is not found.)
"""

print("Hello, World!")

# Variables do not need a type declaration. Python works it out.
name = "Ada"        # str   (text)
age = 36            # int   (whole number)
height = 1.65       # float (decimal number)
likes_math = True   # bool  (True / False)

print(type(name), type(age), type(height), type(likes_math))

# f-strings put values straight into text
print(f"{name} is {age} years old and {height} m tall.")

# Basic arithmetic
print("7 + 2  =", 7 + 2)
print("7 / 2  =", 7 / 2)    # true division -> 3.5
print("7 // 2 =", 7 // 2)   # floor division -> 3
print("7 % 2  =", 7 % 2)    # remainder -> 1
print("7 ** 2 =", 7 ** 2)   # power -> 49

# Converting between types
print(int("42") + 1, str(3.14) + "!", float("2.5") * 2)
