# --- For Loops ---

# A for loop iterates through every item in a list or sequence.
# Indented lines of code are considered part of the loop.
Magicians = ['Plutarch', 'Houdini', 'Quavo']

print("--- Magician Loop ---")
for Magician in Magicians:
    print(Magician)
    print(f"{Magician.upper()} is a magician\n")

# This line is not indented, so it runs only once after the loop finishes.
print(f"{Magician} is not part of the loop (Runs after loop)")

# --- Generating Number Sequences (range()) ---

# range(start, stop) generates numbers up to, but not including, the stop value.
# This is known as the 'off-by-one' issue common in Python slicing.
print("\n--- Range Demonstration ---")
print("Range(1, 5):")
for values in range(1, 5):
    print(values)

# range(stop) starts at 0 by default
print("\nRange(6):")
for values in range(6):
    print(values)

# To create a list of numbers from a range, use the list() constructor
numbers = list(range(6))
print(f"List from range(6): {numbers}")

# range(start, stop, step) allows for an increment/step value
print("\nRange(2, 11, 2) - Even numbers:")
for values in range(2, 11, 2):
    print(values)

# --- List Comprehension Example (Generating Squares) ---

# Creating a list by iterating through a range and performing an operation
squares = []
for value in range(2, 11):
    square = value ** 2
    squares.append(square)
print(f"List of squares: {squares}")