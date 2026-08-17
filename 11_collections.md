# 11 — collections and Standard Library Containers

## WHY

Python's built-in list/dict/set are powerful, but some problems are more naturally represented by specialized containers.

The standard library provides optimized patterns so you do not have to rebuild them manually.

# Counter

## Problem

Count frequencies.

Manual:

```python
frequency = {}

for item in items:
    frequency[item] = frequency.get(item, 0) + 1
```

Counter:

```python
from collections import Counter

frequency = Counter(items)
```

Then:

```python
frequency["python"]
frequency.most_common(3)
```

## Mental model

Counter is essentially a mapping from:

```text
item → count
```

It is one of the most useful standard-library tools for interview and PRA-style problems.

# defaultdict

## Problem

Grouping normally requires initialization:

```python
groups = {}

for employee in employees:
    if employee.department not in groups:
        groups[employee.department] = []

    groups[employee.department].append(employee)
```

With `defaultdict`:

```python
from collections import defaultdict

groups = defaultdict(list)

for employee in employees:
    groups[employee.department].append(employee)
```

The factory `list` creates a new empty list when a missing key is first accessed.

Other examples:

```python
counts = defaultdict(int)
sets = defaultdict(set)
```

# deque

A list is excellent for many operations, but removing repeatedly from the front is expensive because elements may need to shift.

```python
from collections import deque

queue = deque()

queue.append("A")
queue.append("B")

print(queue.popleft())
```

This is a natural queue structure.

Useful methods:

```python
append()
appendleft()
pop()
popleft()
```

# heapq

Python's `heapq` implements a min-heap.

```python
import heapq

numbers = [5, 1, 3, 2]
heapq.heapify(numbers)

print(heapq.heappop(numbers))
```

A heap is useful when you repeatedly need the smallest/highest-priority item without fully sorting the entire collection each time.

Top-k helpers:

```python
heapq.nlargest(3, numbers)
heapq.nsmallest(3, numbers)
```

# bisect

For a sorted list:

```python
import bisect

numbers = [10, 20, 30]
bisect.insort(numbers, 25)
```

Result:

```text
[10, 20, 25, 30]
```

This is useful when maintaining sorted data.

# itertools

`itertools` provides iterator building blocks.

Examples:

```python
from itertools import combinations

pairs = combinations([1, 2, 3], 2)
```

produces combinations without manually implementing nested loops.

Other useful tools include:

```text
product
permutations
combinations
chain
islice
groupby
```

# functools

## reduce

```python
from functools import reduce

result = reduce(lambda a, b: a + b, numbers, 0)
```

## lru_cache

Memoize expensive function calls:

```python
from functools import lru_cache

@lru_cache
def fib(n):
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)
```

## PRA priority

Learn deeply:

1. Counter
2. defaultdict
3. deque

Understand basics of:

4. heapq
5. itertools
6. functools

Do not use specialized containers just to look advanced. Use them when the problem naturally fits.
