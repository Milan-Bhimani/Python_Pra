# 15 — Deep PRA-1 Cheat Sheet: Syntax + Meaning

## Input

```python
x = int(input())
```

Meaning:

```text
read text → convert to int
```

```python
nums = list(map(int, input().split()))
```

Meaning:

```text
line
 ↓
strings
 ↓
integer conversion
 ↓
list
```

Multiple:

```python
a, b = map(int, input().split())
```

## Lists

```python
lst.append(x)
```

Add one object.

```python
lst.extend(values)
```

Add elements from an iterable.

```python
lst.pop()
```

Remove and return last item.

```python
lst.remove(x)
```

Remove first matching value.

```python
lst.sort()
```

Mutate list; returns None.

```python
sorted(lst)
```

Returns a new sorted list.

## Strings

```python
s.lower()
s.upper()
s.casefold()
s.strip()
s.split()
s.replace(a, b)
```

Remember: strings are immutable, so these return new strings.

```python
" ".join(items)
```

Combines strings using a separator.

## Dictionaries

```python
d[key]
```

Requires key to exist.

```python
d.get(key)
```

Safe missing-key access.

```python
d.items()
```

Produces key-value pairs.

```python
d.values()
```

Produces values.

```python
d.keys()
```

Produces keys.

## Sets

```python
s.add(x)
s.remove(x)
s.discard(x)
```

Mathematical:

```python
a | b
a & b
a - b
a ^ b
```

## enumerate

```python
for i, value in enumerate(values):
    ...
```

Meaning:

```text
index + value
```

Start at 1:

```python
enumerate(values, start=1)
```

## zip

```python
for a, b in zip(list_a, list_b):
    ...
```

Meaning:

```text
pair corresponding elements
```

## map

```python
list(map(int, values))
```

Meaning:

```text
apply int() to every element
```

## filter

```python
list(filter(lambda x: x > 35, values))
```

Meaning:

```text
keep values satisfying condition
```

Usually clearer:

```python
[x for x in values if x > 35]
```

## lambda

```python
lambda x: x.salary
```

Means:

```text
a tiny function extracting salary
```

Most important use:

```python
sorted(
    employees,
    key=lambda e: e.salary,
    reverse=True
)
```

## Aggregation

```python
sum(values)
min(values)
max(values)
any(values)
all(values)
len(values)
```

Object aggregation:

```python
sum(e.salary for e in employees)
```

## Search

First matching object:

```python
next(
    (e for e in employees if e.id == target),
    None
)
```

## OOP

```python
class Employee:
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary

    def eligible(self, threshold):
        return self.salary > threshold
```

Think:

```text
class = blueprint/behavior definition
object = instance
self = current instance
__init__ = initialization hook
method = behavior
```

## Collections

```python
from collections import Counter
Counter(items)
```

frequency.

```python
from collections import defaultdict
defaultdict(list)
```

grouping.

```python
from collections import deque
deque()
```

efficient queue/deque operations.

## Python mental translations

```text
"greater than"      → >
"greater/equal"     → >=
"less than"         → <
"descending"        → reverse=True
"ascending"         → default
"case-insensitive"  → casefold()
"frequency"         → Counter
"group by"          → defaultdict
"index + value"      → enumerate
"parallel data"     → zip
"transform"         → map / comprehension
"select"             → filter / comprehension
"sort by field"      → key=lambda
"first match"        → next(generator, None)
"all satisfy"        → all()
"at least one"       → any()
```

## Critical traps

```python
input()       # always str
```

```python
lst.sort()    # None
sorted(lst)   # new list
```

```python
a = b         # reference binding, not copy
```

```python
a == b        # equality
a is b        # identity
```

```python
if not items:
    ...
```

is the idiomatic empty-collection check.

## Security

Never:

```python
eval(user_input)
exec(user_input)
```

Do not hardcode secrets.

Validate external input.

Use parameterized database queries.

Treat file paths, serialized data and external input as untrusted until validated.
