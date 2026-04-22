# Ruzzel Nueva
# 1. Basic List Activities

# Activity 1: Create a List
# Task: Create a list of 3 fruits and print it
print("\nActivity 1: Create a List")
fruits = ["apple", "banana", "cherry"]
print(fruits)

# Activity 2: Access Items
# Task: Print the first and last item
print("\nActivity 2: Access Items")
fruits = ["apple", "banana", "cherry"]
print(f"First item: {fruits[0]}")  # Index 0
print(f"Last item: {fruits[-1]}")   # Index -1

# Activity 3: List Length
# Task: Print how many items are in the list
print("\nActivity 3: List Length")
colors = ["red", "blue", "green", "yellow"]
print(f"List length: {len(colors)}")

# 2. Modify List

# Activity 4: Change Item
# Task: Replace "banana" with "orange"
print("\nActivity 4: Change Item")
fruits = ["apple", "banana", "cherry"]
fruits[1] = "orange"
print(fruits)

# Activity 5: Add Items
# Task: Add "mango" to the end and "grape" at index 1
print("\nActivity 5: Add Items")
fruits = ["apple", "banana"]
fruits.append("mango")  # Adds to the end
fruits.insert(1, "grape") # Inserts at index 1
print(fruits)

# Activity 6: Remove Items
# Task: Remove "banana" and the last item
print("\nActivity 6: Remove Items")
fruits = ["apple", "banana", "cherry"]
fruits.remove("banana") # Removes specific item
fruits.pop()            # Removes last item
print(fruits)

# 3. Looping Through List

# Activity 7: For Loop
# Task: Print each item (Dapat isa-isa gamit ang loop)
print("\nActivity 7: For Loop")
animals = ["dog", "cat", "bird"]
for animal in animals:
    print(animal)

# Activity 8: With Index
# Task: Print index and value
print("\nActivity 8: With Index")
numbers = [10, 20, 30]
for index, value in enumerate(numbers):
    print(f"{index} : {value}")

# 4. List Operations

# Activity 9: Check if Item Exists
print("\nActivity 9: Check if Item Exists")
fruits = ["apple", "banana", "cherry"]
if "banana" in fruits:
    print("Yes, banana is in the list")

# Activity 10: Sorting
# Task: Sort ascending and descending
print("\nActivity 10: Sorting")
numbers = [5, 2, 9, 1]

numbers.sort() # Ascending
print(f"Ascending: {numbers}")

numbers.sort(reverse=True) # Descending
print(f"Descending: {numbers}")

# Activity 11: Copy List
# Task: Create a copy of list1 into list2
print("\nActivity 11: Copy List")
list1 = ["a", "b", "c"]
list2 = list1.copy()
print(f"Original: {list1}")
print(f"Copy: {list2}")
