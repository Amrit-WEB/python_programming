# list is a collection which is ordered and changeable. Allows duplicate members.
# mutable data type
fruits = ["apple", "banana", "orange"]
print(fruits[0])  # Output: apple

# Modifying the list
fruits.append("grape")
print(fruits)  # Output: ['apple', 'banana', 'orange', 'grape']
fruits.remove("banana")
print(fruits)  # Output: ['apple', 'orange', 'grape']   
fruits.insert(1, "kiwi")
print(fruits)  # Output: ['apple', 'kiwi', 'orange', 'grape']
print(len(fruits))  # Output: 4 

#Arrangement of elements in the list
fruits.sort()
print(fruits)  # Output: ['apple', 'grape', 'kiwi', 'orange']
fruits.reverse()    
print(fruits)  # Output: ['orange', 'kiwi', 'grape', 'apple']

#Searching for an element in the list
print("banana" in fruits)  # Output: False
print("apple" in fruits)   # Output: True   

#Indexing and slicing
print(fruits[1])  # Output: kiwi    
print(fruits[-1])  # Output: apple
print(fruits[1:3])  # Output: ['kiwi', 'grape']

# why -1 in index In Python, negative indexing allows you to access elements from the end of a list. When you use -1 as an index, it refers to the last element of the list. For example, in the list `fruits`, `fruits[-1]` will return "apple", which is the last element in the list. This is a convenient way to access elements without needing to know the exact length of the list.

#loops with lists
for item in fruits:
    print(item)