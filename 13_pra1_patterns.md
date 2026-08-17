# 13 — PRA-1 Patterns: Turning English into Code

The most important PRA skill is not syntax.

It is **translation**.

The question describes a business rule in English. You convert it into data structures, conditions and operations.

# Pattern 1 — Class → objects → filter → sort → output

Suppose the specification says:

> Create Employee objects. Find employees whose salary is greater than the given threshold and display them in descending salary order.

Translate:

```text
Employee
 ↓
attributes
 ↓
read N records
 ↓
create objects
 ↓
store in list
 ↓
salary > threshold
 ↓
sort salary descending
 ↓
output
```

Implementation:

```python
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def eligible(self, threshold):
        return self.salary > threshold
```

Then:

```python
result = sorted(
    [e for e in employees if e.eligible(threshold)],
    key=lambda e: e.salary,
    reverse=True
)
```

# Pattern 2 — Dictionary frequency

Requirement:

> Count how many times each word occurs.

Translate:

```text
word → count
```

Implementation:

```python
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1
```

Or:

```python
from collections import Counter

frequency = Counter(words)
```

# Pattern 3 — Dictionary filtering

Requirement:

> Keep employees whose salary exceeds 35,000.

```python
result = {
    name: salary
    for name, salary in salaries.items()
    if salary > 35000
}
```

# Pattern 4 — Dictionary sorting

Requirement:

> Display records in descending order of value.

```python
result = dict(
    sorted(
        data.items(),
        key=lambda item: item[1],
        reverse=True
    )
)
```

Understand every component:

```text
data.items()
    ↓
(key, value)
    ↓
lambda item: item[1]
    ↓
use value as sorting key
    ↓
reverse=True
    ↓
dict()
```

# Pattern 5 — First matching object

```python
found = next(
    (employee for employee in employees
     if employee.id == target_id),
    None
)
```

This is powerful because it stops at the first match instead of scanning unnecessarily after finding one.

# Pattern 6 — Case-insensitive search

Requirement:

> Find employee name ignoring case.

```python
target = target.casefold()

found = next(
    (
        employee
        for employee in employees
        if employee.name.casefold() == target
    ),
    None
)
```

# Pattern 7 — Multiple sorting rules

Requirement:

> Highest salary first. If salaries are equal, sort names alphabetically.

```python
sorted(
    employees,
    key=lambda e: (-e.salary, e.name)
)
```

Why the negative?

Python sorts ascending by default.

```text
salary:
50000 → -50000
40000 → -40000
```

Ascending negative values means the largest original salary comes first.

# Pattern 8 — Aggregation

```python
total = sum(e.salary for e in employees)
```

Average safely:

```python
average = (
    sum(e.salary for e in employees) / len(employees)
    if employees
    else 0
)
```

# Pattern 9 — Group by

```python
from collections import defaultdict

groups = defaultdict(list)

for employee in employees:
    groups[employee.department].append(employee)
```

# Pattern 10 — Input parsing

One line:

```text
10 20 30
```

Use:

```python
numbers = list(map(int, input().split()))
```

Multiple lines:

```python
n = int(input())

for _ in range(n):
    ...
```

## The assessment contract

Always separate:

```text
INPUT
PROCESSING
OUTPUT
```

Do not start coding before understanding the input order.

# Edge cases

Check:
- empty result
- duplicate records
- equal sorting keys
- one record
- zero
- negative values if permitted
- uppercase/lowercase
- missing dictionary keys
- invalid numeric values if the specification permits them

# Exact output

If the expected output is:

```text
No match found
```

do not print:

```text
No matches found.
```

Humans understand both. Automated judges often do not care about your literary creativity.
