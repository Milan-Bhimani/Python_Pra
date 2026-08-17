# 01 — Variables, Types, Operators and Python's Object Model

## WHY: Why do variables exist?

A program needs names for values so that we can reuse and manipulate data.

Instead of:

```python
print((20 + 30) * 2)
```

we can write:

```python
salary = 20
bonus = 30
total = (salary + bonus) * 2
```

The names communicate meaning.

## WHAT: A variable is a name bound to an object

Python does not require:

```text
int salary
```

Instead:

```python
salary = 50000
```

creates or obtains an integer object and binds the name `salary` to it.

Later:

```python
salary = "fifty thousand"
```

is legal because the name can be rebound.

## Dynamic typing does NOT mean no types

This:

```python
x = 10
```

does not mean `x` has no type.

The object `10` has type `int`.

```python
print(type(x))
```

produces something like:

```text
<class 'int'>
```

Python is dynamically typed because the type association is determined at runtime rather than declared statically for the variable name.

## Core types

### int

```python
age = 23
count = -10
```

Python integers have arbitrary precision in normal Python usage. They are not limited to 32-bit or 64-bit integer ranges in the way fixed-width integer types are.

### float

```python
price = 99.95
```

Floating point is approximate binary representation.

This can surprise you:

```python
print(0.1 + 0.2)
```

Do not use binary floating point blindly for exact financial decimal requirements. Decimal arithmetic may be appropriate in real systems.

### bool

```python
active = True
```

`bool` participates in Python's numeric hierarchy:

```python
print(True + True)  # 2
```

Knowing this is useful, but intentionally treating booleans as numbers is usually poor application style.

### str

```python
name = "Milu"
```

Strings are immutable Unicode sequences.

### list

```python
items = [10, 20, 30]
```

Ordered and mutable.

### tuple

```python
point = (10, 20)
```

Ordered and immutable.

### set

```python
ids = {101, 102, 103}
```

Unique elements with efficient membership operations.

### dict

```python
employee = {
    "id": 101,
    "name": "Milu"
}
```

Key-value mapping.

### None

```python
result = None
```

`None` represents absence of a value or "no result" in many APIs.

## Type inspection

```python
value = 10

print(type(value))
print(isinstance(value, int))
```

### Why `isinstance()` is usually better

Suppose:

```python
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()
```

Then:

```python
isinstance(dog, Animal)
```

is `True`, because `Dog` is an `Animal`.

An exact `type()` comparison does not express that relationship.

## Input pipeline

This is fundamental for PRA.

```python
age = int(input())
```

Mechanically:

```text
input()
  ↓
reads text
  ↓
"23"
  ↓
int("23")
  ↓
23
```

Multiple values:

```python
a, b = map(int, input().split())
```

Mechanically:

```text
"10 20"
 ↓
split()
 ↓
["10", "20"]
 ↓
map(int, ...)
 ↓
10, 20 lazily
 ↓
unpacking
 ↓
a=10, b=20
```

## Operators

### Arithmetic

```python
a + b
a - b
a * b
a / b
a // b
a % b
a ** b
```

Important:

```python
7 / 2   # 3.5
7 // 2  # 3
7 % 2   # 1
```

`//` is floor division, not merely "integer division" in every mathematical sense.

### Comparison

```python
a == b
a != b
a > b
a < b
a >= b
a <= b
```

### Logical

```python
age >= 18 and active
role == "admin" or role == "manager"
not active
```

Python short-circuits:

```python
if user is not None and user.is_active:
    ...
```

If `user is not None` is false, Python does not evaluate the second condition.

This can prevent errors.

## Truthiness

Python allows objects to be evaluated as true or false.

Common false-like values:

```python
False
None
0
0.0
""
[]
()
{}
set()
```

Therefore:

```python
if not employees:
    print("No employees")
```

is idiomatic.

## Assignment shortcuts

Swap:

```python
a, b = b, a
```

Unpack:

```python
first, second, third = [10, 20, 30]
```

Star unpacking:

```python
first, *middle, last = [1, 2, 3, 4, 5]
```

Now:

```text
first  = 1
middle = [2, 3, 4]
last   = 5
```

## Common mistakes

1. Forgetting `input()` returns `str`.
2. Using `is` for ordinary equality.
3. Assuming assignment creates a copy.
4. Confusing `/` and `//`.
5. Using `float` when exact decimal arithmetic matters.
6. Writing `if len(items) == 0` when `if not items` is clearer.
