# Definition:
# A dictionary is an unordered, mutable collection of key-value pairs.
# Keys must be unique and immutable, values can be any Python object.

# Use case:
# Use a dictionary to map identifiers to data, such as student IDs to names,
# configuration settings, counts, or lookups where direct access by key is needed.

# Example:
student_scores = {
    "alice": 95,
    "bob": 82,
    "carol": 90,
}

# Dictionary methods:
# len(dict) - number of items
# dict.keys() - view of keys
# dict.values() - view of values
# dict.items() - view of (key, value) pairs
# dict.get(key, default=None) - safely get a value without raising KeyError
# dict.update(other_dict) - merge another dictionary into this one
# dict.pop(key, default=None) - remove a key and return its value
# dict.popitem() - remove and return the last inserted key-value pair
# dict.clear() - remove all items from the dictionary
# dict.copy() - create a shallow copy of the dictionary
# dict.setdefault(key, default=None) - return value for key or set it to default


def print_dictionary_details(d):
    print("Dictionary:", d)
    print("Length:", len(d))
    print("Keys:", list(d.keys()))
    print("Values:", list(d.values()))
    print("Items:", list(d.items()))
    print("Get bob:", d.get("bob", "not found"))
    print("Setdefault david:", d.setdefault("david", 88))
    print("After setdefault:", d)
    print("Pop alice:", d.pop("alice", "no key"))
    print("After pop:", d)
    copy_of_d = d.copy()
    print("Copy:", copy_of_d)
    print("Clear copy, original unchanged:", copy_of_d.clear(), d)


if __name__ == "__main__":
    print_dictionary_details(student_scores)
