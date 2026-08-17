# 07 — Python-Specific Functions: Understand the Pipeline

This chapter is intentionally detailed because these functions are often where Python stops looking like C/Java-style procedural code and starts becoming Python.

---

# enumerate()

## WHY

You often need both:
- the position
- the value

Old-style:

```python
for i in range(len(items)):
    print(i, items[i])
```

Pythonic:

```python
for i, item in enumerate(items):
    print(i, item)
```

## HOW

Conceptually:

```text
items
 ↓
enumerate()
 ↓
(index, value) pairs
 ↓
unpacking
```

Example:

```python
names = ["Amit", "Milu", "Rahul"]

for index, name in enumerate(names, start=1):
    print(index, name)
```

Output:

```text
1 Amit
2 Milu
3 Rahul
```

`enumerate()` does not modify the list.

It produces an iterable of pairs.

## PRA shortcut

```python
for i, employee in enumerate(employees, start=1):
    ...
```

---

# zip()

## WHY

Suppose you have related data stored in separate lists:

```python
names = ["A", "B", "C"]
scores = [80, 90, 70]
```

You want:

```text
A 80
B 90
C 70
```

Use:

```python
for name, score in zip(names, scores):
    print(name, score)
```

## HOW

Conceptually:

```text
names      scores
  A   +      80   → ("A", 80)
  B   +      90   → ("B", 90)
  C   +      70   → ("C", 70)
```

By default, `zip()` stops when the shortest iterable is exhausted.

## Useful creation

```python
data = dict(zip(names, scores))
```

---

# map()

## WHY

You have many values and want to apply the same transformation.

```python
strings = ["10", "20", "30"]
```

Convert each to integer:

```python
numbers = list(map(int, strings))
```

## HOW

Think:

```text
"10" → int → 10
"20" → int → 20
"30" → int → 30
```

`map()` is lazy. It produces results when consumed.

That is why:

```python
map(int, strings)
```

is not itself a normal list.

Use:

```python
list(map(int, strings))
```

when you need a concrete list.

## PRA classic

```python
nums = list(map(int, input().split()))
```

Pipeline:

```text
input text
 ↓
split into strings
 ↓
map int conversion
 ↓
list
```

---

# filter()

## WHY

Keep only values satisfying a condition.

```python
numbers = [10, 20, 35, 40]
```

Keep values above 20:

```python
result = list(filter(lambda x: x > 20, numbers))
```

## Better readability

Usually:

```python
result = [x for x in numbers if x > 20]
```

is easier to read.

Understanding `filter()` is still important because it appears in Python code and tests.

---

# sorted() vs sort()

This distinction is extremely important.

## sort()

```python
numbers.sort()
```

changes the list itself.

It returns `None`.

## sorted()

```python
ordered = sorted(numbers)
```

creates a sorted list without modifying the original iterable.

`sorted()` can work with many iterables, not just lists.

## key=

Suppose:

```python
employees = [
    Employee(1, "A", 50000),
    Employee(2, "B", 30000)
]
```

You want salary order:

```python
sorted(
    employees,
    key=lambda employee: employee.salary
)
```

The key function tells Python:

> "When comparing employees, use this extracted value."

Descending:

```python
sorted(
    employees,
    key=lambda employee: employee.salary,
    reverse=True
)
```

---

# lambda

## WHY

Sometimes you need a tiny function once and do not want to give it a name.

```python
lambda x: x * 2
```

means roughly:

```python
def temporary(x):
    return x * 2
```

## Most important PRA usage

```python
sorted(data, key=lambda x: x.salary)
```

Tuple:

```python
sorted(data, key=lambda x: x[1])
```

Dictionary item:

```python
sorted(data.items(), key=lambda item: item[1])
```

## Multi-key sorting

```python
sorted(
    employees,
    key=lambda e: (-e.salary, e.name)
)
```

This means:
- salary descending
- name ascending

---

# any()

Returns true if at least one item is truthy.

```python
if any(e.salary > 100000 for e in employees):
    print("High earner exists")
```

Think:

```text
false false true false
            ↑
         any = True
```

It short-circuits when it finds a true result.

---

# all()

Returns true only if every item is truthy.

```python
if all(e.salary > 0 for e in employees):
    print("Valid")
```

It short-circuits when it finds false.

---

# min() / max()

Simple:

```python
minimum = min(numbers)
maximum = max(numbers)
```

With objects:

```python
highest = max(
    employees,
    key=lambda e: e.salary
)
```

---

# sum()

```python
total = sum(numbers)
```

Object aggregation:

```python
total_salary = sum(e.salary for e in employees)
```

This generator expression avoids creating an unnecessary intermediate list.

---

# reversed()

```python
for item in reversed(items):
    print(item)
```

It gives reverse iteration.

It does not mean "reverse every iterable into a list."

If you specifically need a list:

```python
result = list(reversed(items))
```

---

# iter() and next()

An iterable can produce an iterator.

```python
it = iter([10, 20, 30])
```

Then:

```python
next(it)
```

produces the next value.

When exhausted, `next()` raises `StopIteration` unless you provide a default:

```python
next(it, None)
```

This becomes important for patterns like:

```python
found = next(
    (e for e in employees if e.id == target),
    None
)
```

Meaning:

> give me the first matching employee, otherwise give me None.

---

# divmod()

```python
q, r = divmod(17, 5)
```

Equivalent conceptually to:

```python
q = 17 // 5
r = 17 % 5
```

---

# abs()

```python
abs(-20)
```

returns:

```text
20
```

---

# round()

```python
round(3.14159, 2)
```

gives:

```text
3.14
```

Do not assume floating-point rounding behaves like decimal arithmetic in every edge case.

---

# isinstance()

```python
isinstance(value, int)
```

checks type membership in the class hierarchy.

---

# callable()

```python
callable(print)
```

asks whether an object can be called.

Functions, classes and certain objects are callable.

---

# Practical PRA combinations

## enumerate + zip

```python
for index, (name, score) in enumerate(
    zip(names, scores),
    start=1
):
    print(index, name, score)
```

## map + input

```python
numbers = list(map(int, input().split()))
```

## filter + sorted

```python
result = sorted(
    filter(lambda x: x > 35, numbers),
    reverse=True
)
```

Or usually clearer:

```python
result = sorted(
    [x for x in numbers if x > 35],
    reverse=True
)
```

## sorted + lambda + objects

```python
result = sorted(
    employees,
    key=lambda employee: employee.salary,
    reverse=True
)
```
