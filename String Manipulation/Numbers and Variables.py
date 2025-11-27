# --- Numbers and Readability ---

# Underscores are used in numbers (integers and floats) to improve readability.
# They are ignored by the interpreter but make large numbers easier to read.
print("--- Numbers ---")
Number = 14_000_000_000
print(f"Readable large number: {Number}")

# Python uses standard mathematical operations (+, -, *, /).
print(f"Addition (5 + 3): {5+3}")
print(f"Multiplication (5 * 8): {5*8}")

# --- Variable Assignment ---

# Multiple assignment allows you to assign values to several variables in one line.
print("\n--- Multiple Assignment ---")
a, b, c = 1, 2, 3
print(f"Assigned values: {a}{b}{c}")

# --- Constants ---

# Python does not have built-in constants, but convention dictates using
# all capital letters to represent variables whose values should not change.
MAX_CONSTANT = 100
print(f"Constant example (MAX_CONSTANT): {MAX_CONSTANT}")