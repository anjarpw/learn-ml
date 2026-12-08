"""Control flow: if/elif/else, for and while loops, match/case.

How to run (from a terminal in the 00-python folder):
    python 00-03-control-flow.py
(On Windows use `py 00-03-control-flow.py` if `python` is not found.)
"""

# --- if / elif / else -------------------------------------------------
score = 78
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"
print("Grade:", grade)

# One-line conditional expression
print("pass" if score >= 60 else "fail")

# Combine conditions with and / or / not
temperature, raining = 24, False
if temperature > 20 and not raining:
    print("Nice day for a walk")

# --- for loop ---------------------------------------------------------
for n in range(1, 6):            # 1, 2, 3, 4, 5
    print(n, "squared is", n * n)

for letter in "abc":             # any sequence can be looped over
    print(letter.upper(), end=" ")
print()

# break stops the loop, continue skips to the next round
for n in range(10):
    if n % 2 == 0:
        continue                 # skip even numbers
    if n > 7:
        break                    # stop at 9
    print("odd:", n)

# --- while loop -------------------------------------------------------
countdown = 3
while countdown > 0:
    print("countdown", countdown)
    countdown -= 1
print("Lift off!")

# --- match / case (Python's "switch", needs Python 3.10+) -------------
def describe_command(command):
    match command.split():
        case ["quit"]:
            return "Exiting"
        case ["go", direction]:
            return f"Walking {direction}"
        case ["add", *numbers]:
            return f"Sum is {sum(int(n) for n in numbers)}"
        case _:                  # the default case
            return "Unknown command"

for cmd in ["quit", "go north", "add 1 2 3", "dance"]:
    print(f"{cmd!r:12} -> {describe_command(cmd)}")

# A simpler switch on plain values, with | meaning "or"
def day_type(day):
    match day:
        case "Sat" | "Sun":
            return "weekend"
        case _:
            return "weekday"

print("Sun is a", day_type("Sun"))
