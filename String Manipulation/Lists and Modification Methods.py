# --- Creating and Accessing Lists ---

# Lists are defined using square brackets [] and can store any type of data.
# It is recommended to use plural names for lists.
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

# Accessing elements by index (similar to C arrays, starts at 0)
print("--- Accessing Lists ---")
print(f"First bicycle: {bicycles[0]}")
print(f"Title Cased first bicycle: {bicycles[0].upper()}")

# Accessing the last element in a list using a negative index (-1)
print(f"Last bicycle: {bicycles[-1]}")
print(f"Full sentence: My first bicycle was a {bicycles[0]}.")

# --- Modifying Lists ---
Motorcycles = ['honda', 'suzuki', 'yamaha']
print("\n--- Modifying Lists ---")
print(f"Original list: {Motorcycles}")

# Changing an item by direct index assignment
Motorcycles[0] = 'ducatti'
print(f"After modification: {Motorcycles}")

# append() adds an item to the end of the list
Motorcycles.append('royal')
print(f"After append: {Motorcycles}")

# insert() adds an item at a specified index, shifting existing elements right
fruits = ['apple', 'banana', 'tomato']
fruits.insert(1, 'pineapple')
print(f"Fruits after insert: {fruits}")

# del statement removes an item permanently by index
del fruits[0]
print(f"Fruits after del: {fruits}")

# pop() removes the last item and allows you to use it later
popped_motorcycle = Motorcycles.pop()
print(f"\nAfter pop(): {Motorcycles}")
print(f"The popped item (reused): {popped_motorcycle}")

# remove() deletes the *first* occurrence of a specific value
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducatti']
too_expensive = 'yamaha'
motorcycles.remove(too_expensive)
print(f"\nList after remove('{too_expensive}'): {motorcycles}")

# --- Sorting and Reversing Lists ---
Cars = ['Toyata', 'Benz', 'Lada', 'Bently']
print("\n--- Sorting and Reversing ---")

# sort() sorts the list alphabetically *permanently*
Cars.sort()
print(f"Permanent sort (A-Z): {Cars}")

# sort(reverse=True) sorts permanently in reverse alphabetical order
Cars.sort(reverse=True)
print(f"Permanent sort (Z-A): {Cars}")

# sorted() sorts the list *temporarily*
Locations = ['Los Angeles', 'Carlifornia', 'Moscow', 'Berlin', 'Atlanta']
print(f"\nOriginal Locations: {Locations}")
print(f"Temporary sorted list: {sorted(Locations)}")
print(f"Original list reverts back: {Locations}")

# reverse() reverses the chronological order *permanently*
Locations.reverse()
print(f"Permanently reversed: {Locations}")

# len() determines the number of items in a list
print(f"There are {len(Locations)} items on the list.")