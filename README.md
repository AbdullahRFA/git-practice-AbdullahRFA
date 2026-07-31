# Project Title: Basic Calculator
# Author:
- **Abdullah Nazmus-Sakib**

# Project Description
## Calculator Operations

This project provides a simple Python implementation for basic arithmetic operations. It includes functions for addition, subtraction, multiplication, and division with built-in error handling.

### Code Implementation

```python
def add(a, b):
    """Returns the sum of a and b."""
    return a + b

def subtract(a, b):
    """Returns the difference of a and b."""
    return a - b

def multiply(a, b):
    """Returns the product of a and b."""
    return a * b

def divide(a, b):
    """
    Returns the quotient of a divided by b.
    Handles division by zero by printing an error message and returning None.
    """
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return None
```

### Features

* **Basic Math**: Supports standard addition, subtraction, and multiplication.
* **Safe Division**: Prevents application crashes by catching `ZeroDivisionError` when a user attempts to divide by zero.

### Usage Example

```python
# Addition
print(add(5, 3))       # Output: 8

# Division by zero safety
print(divide(10, 0))   # Output: Error: Division by zero is not allowed. -> None
```
