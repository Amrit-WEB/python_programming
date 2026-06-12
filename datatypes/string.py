name="Amrit"
print(f"Address of name {id(name)} , Address of Amrit string {id("Amrit")}")
name = "Amritanshu"
print(f"Address of name {id(name)} , Address of Amritanshu string {id("Amritanshu")}")

#string methods
print(name.upper())  # Converts the string to uppercase
print(name.lower())  # Converts the string to lowercase                     
print(name.split())  # Splits the string into a list of words
print(name.replace("Amrit", "Ansh"))  # Replaces occurrences of a substring with another substring
print(name.find("ansh"))  # Finds the index of the first occurrence of a substring  

# is these methods returning new string or modifying the existing string?
# yes, these methods are returning new string and not modifying the existing string because strings are immutable in python.

#so,basically whoever datatype is immutable, it will return new value when we perform any operation on it and not modify the existing value.

# -------
# All methods of string are:-
# - upper(): Converts all characters in the string to uppercase. Example: "hello".upper() returns "HELLO".
# - lower(): Converts all characters in the string to lowercase. Example: "HELLO".lower() returns "hello".
# - split(): Splits the string into a list of substrings based on a specified delimiter. Example: "hello world".split() returns ["hello", "world"].
# - replace(old, new): Replaces occurrences of a specified substring (old) with another substring (new). Example: "hello world".replace("world", "there") returns "hello there".
# - find(sub): Returns the index of the first occurrence of a specified substring (sub) in the string. If the substring is not found, it returns -1. Example: "hello world".find("world") returns 6.                
print(name[0])
print(name[-1])
print(name[0:5])
print(len(name))