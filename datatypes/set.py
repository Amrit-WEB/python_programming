"""Example of Python set, definition, properties, common methods, and use cases."""

# Definition:
# A set is an unordered collection of unique, immutable elements.
# It is useful when you need membership testing, duplicate removal, or set operations.

# Properties:
# - Unordered: elements have no fixed position.
# - Unique: duplicate values are automatically removed.
# - Mutable: you can add or remove items after creation.
# - Elements must be hashable: e.g. numbers, strings, tuples.

# Create sets
empty_set = set()
fruits = {"apple", "banana", "cherry"}
more_fruits = set(["banana", "kiwi", "orange"])

# Duplicate removal example
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)

# Common methods
fruits.add("date")
fruits.remove("apple")  # raises KeyError if item not found
fruits.discard("fig")  # no error if item not found

# Set operations
common = fruits.intersection(more_fruits)
all_items = fruits.union(more_fruits)
diff = fruits.difference(more_fruits)
exclusive = fruits.symmetric_difference(more_fruits)

# Membership testing
has_banana = "banana" in fruits
has_apple = "apple" not in fruits

# Useful use case: remove duplicates and compare collections
users_from_app1 = {"alice", "bob", "carol"}
users_from_app2 = {"bob", "dave", "eve"}
common_users = users_from_app1 & users_from_app2
all_users = users_from_app1 | users_from_app2

# Example function using sets

def unique_sorted_elements(iterable):
    """Return unique elements from an iterable in sorted order."""
    return sorted(set(iterable))



print("fruits:", fruits)
print("more_fruits:", more_fruits)
print("common:", common)
print("all_items:", all_items)
print("diff:", diff)
print("exclusive:", exclusive)
print("has_banana:", has_banana)
print("has_apple:", has_apple)
print("common_users:", common_users)
print("all_users:", all_users)
print("unique_sorted_elements(numbers):", unique_sorted_elements(numbers))
