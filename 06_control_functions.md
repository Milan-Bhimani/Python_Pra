# 06 — Control Flow, Functions, Arguments and Scope

## WHY

Programs need decisions, repetition and reusable behavior.

Without functions, a program becomes one giant block where changing one rule requires editing many places.

## Conditions

```python
if salary >= 50000:
    grade = "A"
elif salary >= 30000:
    grade = "B"
else:
    grade = "C"
```

The conditions are evaluated from top to bottom. Once one condition is true, its block executes and the remaining branches are skipped.

## Loops

### for

A Python `for` loop iterates over an iterable.

```python
for item in items:
    print(item)
```

It does not fundamentally mean "repeat this code N times." It means:

> obtain an iterator and repeatedly request the next item.

That is why this works:

```python
for character in "Python":
    print(character)
```

and:

```python
for key in {"a": 1, "b": 2}:
    print(key)
```

## range()

```python
range(5)
```

represents:

```text
0 1 2 3 4
```

Other forms:

```python
range(start, stop)
range(start, stop, step)
```

The stop is excluded.

## break / continue

`break` terminates the loop.

`continue` skips the rest of the current iteration.

```python
for employee in employees:
    if employee.salary < 0:
        continue

    if employee.id == target:
        print(employee)
        break
```

## Functions

```python
def add(a, b):
    return a + b
```

Think of a function as a named operation with inputs and an output.

```text
inputs
  ↓
function
  ↓
return value
```

## return vs print

This distinction is critical.

```python
def square(x):
    print(x * x)
```

prints a value but returns `None`.

Whereas:

```python
def square(x):
    return x * x
```

produces a value that the caller can use.

```python
result = square(5)
```

PRA specifications may explicitly require a return value. Follow the contract.

## Default arguments

```python
def greet(name, prefix="Hello"):
    return f"{prefix}, {name}"
```

Calling:

```python
greet("Milu")
```

uses the default.

## Keyword arguments

```python
greet(name="Milu", prefix="Hi")
```

Keyword arguments make intent clearer.

## *args

```python
def total(*numbers):
    return sum(numbers)
```

Inside the function, `numbers` is a tuple.

```python
total(1, 2, 3, 4)
```

conceptually gives:

```python
numbers == (1, 2, 3, 4)
```

## **kwargs

```python
def show(**data):
    return data
```

Calling:

```python
show(name="Milu", age=23)
```

creates a dictionary-like mapping of keyword arguments.

## Positional-only and keyword-only

```python
def func(a, /, b, *, c):
    ...
```

- `a` must be positional
- `b` may be positional or keyword
- `c` must be keyword

Useful in API design.

## Scope and LEGB

Python resolves names through:

```text
Local
Enclosing
Global
Built-in
```

Example:

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()

outer()
```

The nearest applicable binding wins.

## global

```python
count = 0

def increment():
    global count
    count += 1
```

This changes the module-level binding.

It works, but global mutable state usually makes systems harder to reason about and test.

## nonlocal

```python
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment
```

`nonlocal` changes a variable in the enclosing function scope.

## Recursion

```python
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)
```

Every recursive call creates another frame. A missing base case causes unbounded recursion until Python raises a recursion-related error.

## Mutable default argument trap

Do not write:

```python
def add(item, items=[]):
    items.append(item)
    return items
```

The default list is created once, not freshly for every call.

Correct:

```python
def add(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

## PRA connection

You should be able to turn a specification into:

```text
input
 ↓
function/class
 ↓
loop
 ↓
condition
 ↓
collection update
 ↓
return/output
```
