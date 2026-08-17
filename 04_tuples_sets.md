# 04 — Tuples, Sets and Frozensets

## Part A — Tuples

### WHY

Sometimes data represents one fixed record rather than a collection that should be modified.

Example:

```python
point = (10, 20)
```

### WHAT

A tuple is an ordered immutable sequence.

```python
point[0]
point[1]
```

You cannot:

```python
point[0] = 50
```

### Why immutability is useful

Immutable values are safer to share because code cannot accidentally modify them through another reference.

Tuples are also commonly used for multiple return values:

```python
def get_employee():
    return 101, "Milu", 50000

employee_id, name, salary = get_employee()
```

Python is actually returning a tuple-like packed result.

### One-element tuple

```python
x = (10,)
```

Without the comma:

```python
x = (10)
```

is simply the integer `10`.

## Part B — Sets

### WHY

Use a set when uniqueness and membership matter more than ordering.

```python
blocked = {"admin", "root", "system"}
```

Then:

```python
if username in blocked:
    ...
```

### WHAT

A set stores unique hashable elements.

```python
numbers = {1, 2, 2, 3}
```

results in a set containing:

```text
1, 2, 3
```

### Core operations

```python
s.add(x)
s.update(values)
s.remove(x)
s.discard(x)
```

`remove()` raises an error if the item does not exist.

`discard()` silently does nothing when it is absent.

### Mathematical operations

```python
a | b   # union
a & b   # intersection
a - b   # difference
a ^ b   # symmetric difference
```

Example:

```python
frontend = {"HTML", "CSS", "JS"}
backend = {"Python", "SQL", "JS"}

print(frontend & backend)
```

produces the shared elements.

### Membership complexity

Sets are implemented around hashing, so membership is typically O(1) average-case.

That makes:

```python
blocked = set(blocked_users)

if user in blocked:
    ...
```

preferable to repeatedly scanning a large list.

## Frozenset

A `frozenset` is an immutable set.

```python
permissions = frozenset({"read", "write"})
```

It can be used where a hashable set-like object is required.

## Common mistakes

- expecting indexing on sets
- assuming a set is sorted
- putting unhashable mutable objects into a set
- using `remove()` when absence is normal
- confusing tuple immutability with deep immutability: a tuple can contain a mutable list
