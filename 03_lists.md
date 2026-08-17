# 03 — Lists: Storage, Mutation, Methods and Algorithms

## WHY

A list is the default choice when you have an ordered collection and need to add, remove or update elements.

PRA problems frequently use:

```python
employees = []
products = []
students = []
```

and then populate them.

## WHAT

A Python list is a mutable, ordered sequence.

```python
numbers = [10, 20, 30]
```

You can:
- index it
- slice it
- change elements
- append
- remove
- sort

## Indexing

```python
numbers[0]
numbers[-1]
```

## Mutation

```python
numbers[0] = 99
```

The list itself changes.

## append vs extend

This distinction causes many bugs.

```python
items = [1, 2]

items.append([3, 4])
```

Now:

```python
[1, 2, [3, 4]]
```

`append()` adds **one object**.

By contrast:

```python
items = [1, 2]
items.extend([3, 4])
```

gives:

```python
[1, 2, 3, 4]
```

`extend()` consumes an iterable and adds its elements.

## insert

```python
items.insert(1, "X")
```

puts `"X"` before index 1.

Because elements may need to shift, inserting near the front is generally O(n).

## remove vs pop

```python
items.remove(value)
```

removes by value.

```python
items.pop(index)
```

removes by position and returns the removed value.

```python
last = items.pop()
```

is useful for stack behavior.

## Searching

```python
items.index(value)
items.count(value)
```

Both may scan the list.

## Sorting

### In-place

```python
numbers.sort()
```

This modifies `numbers`.

The return value is `None`.

### New list

```python
ordered = sorted(numbers)
```

The original remains unchanged.

### Descending

```python
numbers.sort(reverse=True)
```

or:

```python
ordered = sorted(numbers, reverse=True)
```

### Custom sorting

```python
students = [
    ("A", 80),
    ("B", 95),
    ("C", 70)
]

ordered = sorted(students, key=lambda x: x[1], reverse=True)
```

Python calls the key function to determine what value should be compared.

The tuples remain intact.

## List comprehensions

Instead of:

```python
squares = []

for x in numbers:
    squares.append(x * x)
```

write:

```python
squares = [x * x for x in numbers]
```

Filter:

```python
positive = [x for x in numbers if x > 0]
```

Transform + filter:

```python
result = [x * 2 for x in numbers if x > 10]
```

Read it as:

> For each x in numbers, include x*2 if x > 10.

## Nested lists

```python
matrix = [
    [1, 2],
    [3, 4]
]

print(matrix[1][0])
```

Flatten:

```python
flat = [value for row in matrix for value in row]
```

## Copying

```python
a = [1, 2, 3]
b = a
```

aliases the same list.

Use:

```python
b = a.copy()
```

for an independent outer list.

For nested structures:

```python
import copy
b = copy.deepcopy(a)
```

may be required.

## PRA master pattern

```python
result = sorted(
    [employee for employee in employees
     if employee.salary > 35000],
    key=lambda employee: employee.salary,
    reverse=True
)
```

This has three stages:

```text
employees
   ↓
filter salary > 35000
   ↓
temporary list
   ↓
sort by salary
   ↓
descending result
```

## Complexity

Approximate useful mental model:

| Operation | Typical complexity |
|---|---:|
| index | O(1) |
| append | amortized O(1) |
| search | O(n) |
| insert front | O(n) |
| delete front | O(n) |
| sort | O(n log n) |

You do not need to calculate complexity for every PRA problem, but you should understand why repeated list searches can become expensive.

## Common mistakes

- confusing append and extend
- assigning the result of `.sort()`
- modifying a list while iterating over it
- accidental aliases
- sorting by the wrong field
