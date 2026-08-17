# 08 — Comprehensions, Lambda and Functional Thinking

## WHY

Python often lets you describe a transformation directly rather than manually building a collection.

The important skill is not writing the shortest possible line. It is recognizing a data transformation.

## List comprehension

Traditional:

```python
squares = []

for x in numbers:
    squares.append(x * x)
```

Comprehension:

```python
squares = [x * x for x in numbers]
```

Read it as:

> create a list containing `x*x` for every `x` in numbers.

## Filtering

```python
positive = [x for x in numbers if x > 0]
```

Read:

> include x for each x in numbers if x > 0.

## Transform + filter

```python
result = [
    x * 2
    for x in numbers
    if x > 35
]
```

Pipeline:

```text
numbers
 ↓
keep x > 35
 ↓
multiply remaining x by 2
 ↓
new list
```

## Dictionary comprehension

```python
squares = {
    x: x * x
    for x in range(5)
}
```

Filter:

```python
result = {
    name: salary
    for name, salary in salaries.items()
    if salary > 35000
}
```

## Set comprehension

```python
lengths = {len(word) for word in words}
```

Duplicates disappear because the output is a set.

## Generator expressions

List:

```python
sum([x * x for x in numbers])
```

creates a complete list first.

Generator:

```python
sum(x * x for x in numbers)
```

produces values lazily.

For large data, this can save memory.

## lambda

A lambda is an anonymous function expression.

```python
lambda x: x * 2
```

The most useful PRA case is a sorting key.

## map/filter/reduce

### map

Transformation:

```python
list(map(lambda x: x * 2, numbers))
```

### filter

Selection:

```python
list(filter(lambda x: x > 35, numbers))
```

### reduce

Repeatedly combine values:

```python
from functools import reduce

total = reduce(lambda a, b: a + b, numbers, 0)
```

For ordinary sums, use:

```python
sum(numbers)
```

The goal is clarity, not demonstrating that you know `reduce()` exists.

## Nested comprehensions

Example:

```python
matrix = [[1, 2], [3, 4]]

flat = [
    value
    for row in matrix
    for value in row
]
```

Read it in order:

```text
for each row
    for each value in row
        include value
```

Do not write deeply nested comprehensions if a normal loop would be easier to understand.

## Conditional expressions

```python
status = "Pass" if marks >= 40 else "Fail"
```

This is an expression, not a statement block.

## PRA connection

A large portion of scenario problems can be reduced to:

```text
FILTER
TRANSFORM
SORT
AGGREGATE
```

For example:

```python
result = sorted(
    [e.name for e in employees if e.salary > 35000],
    key=str.casefold
)
```

That one statement combines:
- object access
- filtering
- transformation
- sorting
- string normalization
