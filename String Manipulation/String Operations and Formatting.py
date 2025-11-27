# python_strings.py

# Demonstrating various string methods

name = "Kenneth Ako"

# title() method changes each word to Title Case.
print(f"Original name: {name}")
print(f"Title Case: {name.title()}")

# upper() changes the string to all uppercase.
print(f"Uppercase: {name.upper()}")

# lower() changes the string to all lowercase.
print(f"Lowercase: {name.lower()}")

# --- Combining Strings (f-strings) ---
firstname = 'kenneth '
lastname = " Ako"

# Clean up initial whitespace before combination
firstname = firstname.rstrip()
lastname = lastname.lstrip()

# f-strings (formatted string literals) compile strings efficiently
fullname = f"{firstname} {lastname}"
print("\n--- Full Name Demonstration ---")
print(f"Hello, {fullname.upper()}!")

# Python uses C-style escape sequences like \t (tab) and \n (newline).
print(firstname, "\t code\nHow are u")

# lstrip() and rstrip() temporarily remove whitespace from the left/right.
# To remove the automatic newline print() adds, use end="".
print(firstname.rstrip(), end=""); print(lastname.lstrip())

# --- Removing Prefixes and Suffixes ---
print("\n--- Prefix/Suffix Removal ---")
nostarch_url = 'https://nostarch.com'
# removeprefix() removes a specified string from the start.
nostarch_url = nostarch_url.removeprefix('https://')
print(f"URL after removing prefix: {nostarch_url}")

filename = "Image.png"
Suffix_to_remove = ".png"
# removesuffix() removes a specified string from the end.
newsuffix = filename.removesuffix(Suffix_to_remove)
print(f"Original filename: {filename}")
print(f"Filename after removing suffix: {newsuffix}")