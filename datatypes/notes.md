# Python Notes: Mutability aur Immutability

## 1. Mutability kya hai?

- Mutable objects wo hote hain jinhe modify kiya ja sakta hai bina naya object banaye.
- Agar aap object ke content ko change kar sakte ho, to wo mutable hai.

## 2. Immutability kya hai?

- Immutable objects change nahi kiye ja sakte bina naya object banaye.
- Agar aap kisi operation ke baad naya object milta hai, to original object same rahta hai.

## 3. Python me immutable datatypes

- `int`
- `float`
- `complex`
- `bool`
- `str`
- `tuple`
- `frozenset`
- `bytes`

### Example:

```python
x = 10
print(id(x))
x = x + 5
print(id(x))  # naya object banega

s = "hello"
s = s.upper()
print(s)
```

## 4. Python me mutable datatypes

- `list`
- `dict`
- `set`
- `bytearray`
- custom objects (class instances)

### Example:

```python
arr = [1, 2, 3]
print(id(arr))
arr.append(4)
print(arr)
print(id(arr))  # same object, content badla

d = {'a': 1}
d['b'] = 2
print(d)
```

## 5. Deep copy aur shallow copy

- Shallow copy: object ka ek new outer container banata hai, lekin nested objects same references ko point karte hain.
- Deep copy: poore object tree ka naya copy banata hai, nested objects bhi alag copies hote hain.

```python
import copy

original = [1, [2, 3], 4]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[1].append(5)
print("original=", original)   # [1, [2, 3, 5], 4]
print("shallow=", shallow)     # [1, [2, 3, 5], 4] -> nested list same hai
print("deep=", deep)           # [1, [2, 3], 4] -> nested list alag copy hai
```

## 6. Summary

- Immutable objects: fixed value, har modification par naya object banta hai.
- Mutable objects: content change hota hai, same object re-use hota hai.
- Shallow copy important hai jab aapko sirf top-level copy chahiye.
- Deep copy jab nested structures ko completely independent copy chahiye.
