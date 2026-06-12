# Tuple is an immutable sequence type in Python. It is similar to a list, but once a tuple is created, its elements cannot be modified. Tuples are defined using parentheses () and can contain elements of different data types.
# immutable data type

data = (1, "hello", 3.14)
print(data[0])  # Output: 1 

data[0] = 2  # This will raise a TypeError because tuples are immutable
# However, you can create a new tuple by concatenating existing tuples
new_data = data + (4, 5)    
print(new_data)  # Output: (1, 'hello', 3.14, 4, 5)

# so whoever is immutable data type is not changeable but we can create a new one by concatenating existing one.
# Tuples also support indexing and slicing, just like lists
print(data[1])  # Output: hello 
print(data[-1])  # Output: 3.14
print(data[0:2])  # Output: (1, 'hello')

# Tuples can be used to store related pieces of information together, such as coordinates or RGB color values
coordinates = (10, 20)
print(coordinates)  # Output: (10, 20)  
color = (255, 0, 0)  # RGB color for red
print(color)  # Output: (255, 0, 0)

