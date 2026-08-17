# 10 — Exceptions, Files, Modules and Program Structure

## WHY

Real programs encounter invalid input, missing files, network failures and other conditions outside the happy path.

Python uses exceptions to represent abnormal conditions.

## WHAT

An exception interrupts normal execution and searches for a matching handler.

```python
try:
    value = int(input())
except ValueError:
    print("Invalid number")
```

## HOW

If `int()` raises `ValueError`:

```text
try block
   ↓
exception occurs
   ↓
normal flow stops
   ↓
matching except block
   ↓
continue after handler
```

## Specific exception handling

Prefer:

```python
except ValueError:
```

over:

```python
except Exception:
```

when you know what failure you expect.

Catching everything can hide programming bugs.

## else

Runs when no exception occurred:

```python
try:
    result = int(input())
except ValueError:
    print("Invalid")
else:
    print(result)
```

## finally

Runs whether the operation succeeded or failed:

```python
finally:
    print("Cleanup")
```

This is useful for cleanup, although context managers are often better for resources.

## raise

You can deliberately signal invalid state:

```python
if amount < 0:
    raise ValueError("Amount cannot be negative")
```

## Custom exceptions

```python
class InsufficientBalanceError(ValueError):
    pass
```

## Files

Use a context manager:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

The `with` statement ensures cleanup even if an exception occurs.

## File modes

```text
r  read
w  overwrite/create
a  append
x  exclusive creation
b  binary
```

## pathlib

```python
from pathlib import Path

path = Path("data.txt")

if path.exists():
    text = path.read_text(encoding="utf-8")
```

`pathlib` is generally cleaner than manually constructing platform-specific path strings.

## Modules

A module is typically a Python file containing reusable definitions.

```python
# math_utils.py
def add(a, b):
    return a + b
```

Then:

```python
from math_utils import add

print(add(2, 3))
```

## __name__

```python
def main():
    print("Running")

if __name__ == "__main__":
    main()
```

When the file is executed directly, `__name__` is `"__main__"`.

When imported, it normally has its module name.

This lets you separate reusable definitions from direct execution.

## Packages

A package organizes modules into directories.

In real projects, structure matters:

```text
project/
    app/
        __init__.py
        models.py
        services.py
        utils.py
    tests/
```

## PRA relevance

PRA usually does not require complex package architecture. But understanding modules prevents you from treating Python as one giant script.

## Common mistakes

- catching all exceptions blindly
- swallowing errors
- forgetting file cleanup
- hardcoding operating-system paths
- putting executable code at module import time unnecessarily
