# Python Modules, Packages & Project Structure

## Table of Contents

1. Module
2. Package
3. `__init__.py`
4. Naming Conventions (PEP 8)
5. Project Structure
6. Imports
7. Best Practices
8. Quick Summary

---

# 1. Module

A **module** is a single Python file (`.py`) that contains Python code such as functions, classes, and variables.

### Example

```python
# calculator.py

def add(a, b):
    return a + b
```

Using the module:

```python
from calculator import add

result = add(10, 20)
print(result)
```

`calculator.py` is a module.

---

# 2. Package

A **package** is a directory that contains multiple related modules.

### Example

```text
project/
│
├── utils/
│   ├── calculator.py
│   ├── validator.py
│   └── formatter.py
│
└── main.py
```

Usage:

```python
from utils.calculator import add
```

Packages help organize code into logical groups.

---

# 3. **init**.py

`__init__.py` is a special file inside a package.

### Example

```text
utils/
│
├── __init__.py
├── calculator.py
└── validator.py
```

### Purpose

- Marks a directory as a package
- Allows package initialization
- Simplifies imports

Example:

```python
# utils/__init__.py

from .calculator import add
```

Now you can write:

```python
from utils import add
```

---

# 4. Naming Conventions (PEP 8)

PEP 8 is Python's official style guide.

## Variables

Use snake_case.

```python
first_name = "John"
total_salary = 50000
```

---

## Functions

Use snake_case.

```python
def calculate_salary():
    pass
```

---

## Classes

Use PascalCase.

```python
class UserService:
    pass
```

---

## Constants

Use UPPER_CASE.

```python
MAX_RETRY_COUNT = 3
DATABASE_URL = "localhost"
```

---

## File Names

Use snake_case.

```text
user_service.py
database_config.py
auth_handler.py
```

---

## Package Names

Use lowercase names.

```text
models
services
utils
database
```

---

# 5. Project Structure

## Small Project

```text
project/
│
├── main.py
├── requirements.txt
├── README.md
│
├── models/
├── services/
├── utils/
└── tests/
```

---

## Example Project

```text
project/
│
├── main.py
│
├── models/
│   └── user.py
│
├── services/
│   └── user_service.py
│
├── utils/
│   └── helper.py
│
└── tests/
    └── test_user.py
```

---

# 6. Imports

## Import Entire Module

```python
import calculator

result = calculator.add(10, 20)
```

---

## Import Specific Function

```python
from calculator import add

result = add(10, 20)
```

---

## Import Multiple Functions

```python
from calculator import add, subtract
```

---

## Avoid Wildcard Imports

```python
from calculator import *
```

Not recommended because:

- Reduces readability
- Creates naming conflicts
- Makes debugging harder

---

# 7. Best Practices

## Keep Files Focused

Each file should have a single responsibility.

```text
user_service.py
auth_service.py
database.py
```

---

## Group Related Code

```text
models/
services/
utils/
```

---

## Use Meaningful Names

Good:

```python
def create_user():
    pass
```

Avoid:

```python
def do_stuff():
    pass
```

---

## Follow PEP 8

- snake_case for variables and functions
- PascalCase for classes
- UPPER_CASE for constants

---

# Recommended Folder Layout

```text
my_project/
│
├── app/
│   ├── models/
│   ├── services/
│   ├── utils/
│   └── database/
│
├── tests/
│
├── requirements.txt
├── README.md
└── main.py
```

---

# 8. Quick Summary

| Concept       | Description                    |
| ------------- | ------------------------------ |
| Module        | A single `.py` file            |
| Package       | A directory containing modules |
| `__init__.py` | Package initialization file    |
| Variable Name | `snake_case`                   |
| Function Name | `snake_case`                   |
| Class Name    | `PascalCase`                   |
| Constant Name | `UPPER_CASE`                   |
| File Name     | `snake_case.py`                |
| Package Name  | `lowercase`                    |

---

# Example Structure

```text
my_project/
│
├── main.py
│
├── services/
│   └── user_service.py
│
├── models/
│   └── user.py
│
└── utils/
    └── helper.py
```

This structure is clean, scalable, and commonly used in Python projects.
