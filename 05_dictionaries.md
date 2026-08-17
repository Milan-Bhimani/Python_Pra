# 05 — Dictionaries: The Most Important PRA Collection

## WHY

Scenario problems often describe entities with named properties:

```text
employee id
employee name
salary
department
```

A dictionary naturally represents this relationship.

```python
employee = {
    "id": 101,
    "name": "Milu",
    "salary": 50000
}
```

Dictionaries are also ideal for:
- counting
- grouping
- lookup
- aggregation
- mapping IDs to objects

## WHAT

A dictionary maps keys to values.

Keys must be hashable.

```python
data[key] = value
```

## Access

```python
employee["name"]
```

This assumes the key exists.

If it does not:

```python
employee["department"]
```

raises `KeyError`.

For optional data:

```python
employee.get("department")
```

returns `None` if absent.

Or:

```python
employee.get("department", "Unknown")
```

## Why get() matters

Compare:

```python
if key in data:
    value = data[key]
```

with:

```python
value = data.get(key)
```

The second is concise when you only need a default.

## Mutation

```python
employee["salary"] = 55000
employee["city"] = "Ahmedabad"
```

Both update and create keys.

```python
employee.update({
    "role": "Backend Developer",
    "level": "Junior"
})
```

## Iteration

```python
for key in employee:
    print(key)
```

Values:

```python
for value in employee.values():
    print(value)
```

Both:

```python
for key, value in employee.items():
    print(key, value)
```

## Dictionary comprehensions

Transform:

```python
squares = {x: x * x for x in range(5)}
```

Filter:

```python
high_salary = {
    name: salary
    for name, salary in salaries.items()
    if salary > 35000
}
```

## Counting

Without Counter:

```python
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1
```

The idea is important:

```text
get existing count
       +
     1
       ↓
store new count
```

With Counter:

```python
from collections import Counter

frequency = Counter(words)
```

## Grouping

```python
from collections import defaultdict

groups = defaultdict(list)

for employee in employees:
    groups[employee.department].append(employee)
```

The first time a department appears, `defaultdict(list)` automatically creates an empty list.

## Sorting by value

Suppose:

```python
scores = {
    "A": 70,
    "B": 90,
    "C": 80
}
```

`items()` gives key-value pairs:

```text
("A", 70)
("B", 90)
("C", 80)
```

Then:

```python
sorted(
    scores.items(),
    key=lambda item: item[1],
    reverse=True
)
```

means:

> sort each `(key, value)` pair using the value at index 1, highest first.

To rebuild a dictionary:

```python
ordered = dict(
    sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )
)
```

## Dictionary ordering

Modern Python dictionaries preserve insertion order.

That does **not** mean "the dictionary automatically sorts itself."

If you need sorted order, explicitly create that order.

## PRA patterns

### ID lookup

```python
employee_by_id = {
    employee.id: employee
    for employee in employees
}

employee = employee_by_id.get(target_id)
```

This can turn repeated searches into efficient lookups.

### Aggregation

```python
department_total = {}

for employee in employees:
    department_total[employee.department] = (
        department_total.get(employee.department, 0)
        + employee.salary
    )
```

## Common mistakes

- confusing `d[key]` and `d.get(key)`
- sorting keys when you meant values
- forgetting `.items()`
- mutating a dictionary while iterating over it
- assuming insertion order means sorted order
