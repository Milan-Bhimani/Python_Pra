# 12 — Advanced Python and Programming-Engineer Depth

This chapter is intentionally beyond the minimum PRA syllabus.

The purpose is to understand why Python behaves the way it does and to build production-level instincts.

# 1. Mutability and references

Consider:

```python
a = [1, 2]
b = a
b.append(3)
```

`a` changes because both names refer to the same mutable object.

Now:

```python
a = 10
b = a
```

Integers are immutable. Rebinding `b` does not mutate `a`.

This distinction is fundamental.

# 2. Shallow and deep copying

```python
import copy

a = [[1, 2], [3, 4]]

b = copy.copy(a)
c = copy.deepcopy(a)
```

A shallow copy creates a new outer container but nested references can remain shared.

A deep copy recursively copies nested objects where possible.

Do not automatically use `deepcopy()`. It can be expensive and may copy more state than intended. Prefer designing data flow so unnecessary shared mutable state does not exist.

# 3. Function closures

A closure occurs when an inner function remembers values from an enclosing scope.

```python
def multiplier(factor):
    def multiply(value):
        return value * factor

    return multiply

double = multiplier(2)

print(double(5))
```

Why does `double()` remember `factor`?

Because the inner function retains access to the enclosing scope's variable.

This concept powers decorators and many functional patterns.

# 4. Decorators

A decorator transforms or wraps a callable.

```python
from functools import wraps

def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling:", func.__name__)
        return func(*args, **kwargs)

    return wrapper
```

Usage:

```python
@log_call
def add(a, b):
    return a + b
```

The `@log_call` syntax is essentially a convenient way of replacing the function with the decorated result.

## Production rule

Use `functools.wraps`. Otherwise metadata such as the function name and documentation can be lost.

# 5. Generators

A generator produces values lazily.

```python
def numbers():
    yield 1
    yield 2
    yield 3
```

Calling:

```python
g = numbers()
```

does not immediately execute the whole function.

Values are produced as iteration requests them.

This matters for memory:

```python
sum(x * x for x in range(10_000_000))
```

does not construct a 10-million-element list first.

# 6. Iterator protocol

Python's `for` loop is built around iteration.

Conceptually:

```python
iterator = iter(collection)

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break

    ...
```

This explains why objects implementing `__iter__` and `__next__` can participate in `for`.

# 7. Context managers

A context manager defines controlled setup and cleanup.

```python
with open("file.txt") as file:
    data = file.read()
```

The `with` statement ensures the resource is cleaned up even when an exception occurs.

Custom context managers can implement:

```python
__enter__
__exit__
```

or use `contextlib.contextmanager`.

# 8. Properties

A property lets attribute-like access invoke controlled logic.

```python
class Employee:
    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")

        self._salary = value
```

Then:

```python
employee.salary = 50000
```

looks like normal attribute access while validation runs.

# 9. Dataclasses

For data-centric classes:

```python
from dataclasses import dataclass

@dataclass
class Employee:
    id: int
    name: str
    salary: float
```

This reduces repetitive boilerplate.

It is particularly useful when a class mostly stores data rather than implementing a large behavior model.

# 10. Type hints

```python
def add(a: int, b: int) -> int:
    return a + b
```

Type hints document intended types and enable static analysis tools.

They generally do not automatically enforce runtime types.

More expressive:

```python
from typing import Iterable

def total(values: Iterable[int]) -> int:
    return sum(values)
```

# 11. Async programming

```python
import asyncio

async def task():
    await asyncio.sleep(1)
    return "done"
```

`async` and `await` describe cooperative asynchronous execution.

They are particularly useful for I/O-heavy applications where tasks spend time waiting on external resources.

Async does not magically make CPU-heavy calculations faster.

# 12. Threading vs multiprocessing vs asyncio

## Threading

Useful when work is I/O-bound or when integrating APIs that benefit from threads.

In standard CPython execution, the GIL historically limits simultaneous execution of Python bytecode across threads. Python's runtime is evolving, including free-threaded builds, so avoid treating the GIL as a permanent universal rule.

## Multiprocessing

Separate processes have separate interpreter state and can achieve true CPU parallelism.

There is overhead for process creation and inter-process communication.

## asyncio

One event loop can coordinate many asynchronous I/O operations cooperatively.

Choose concurrency architecture based on the workload.

# 13. Memory management

CPython primarily uses reference counting.

When an object's reference count reaches zero, its memory can usually be reclaimed immediately.

Reference cycles can defeat simple reference counting, so CPython also has cyclic garbage collection.

You can inspect garbage-collector behavior:

```python
import gc

print(gc.get_count())
```

Do not manually call garbage collection as a routine performance strategy without measuring a real problem.

# 14. GIL

The Global Interpreter Lock is a CPython implementation mechanism historically preventing multiple threads from executing Python bytecode simultaneously in the traditional build.

This matters when discussing CPU-bound threading.

It does not mean:

> Python cannot do concurrency.

Python can perform:
- I/O concurrency
- multiprocessing
- asynchronous programming
- native-code parallelism
- and increasingly free-threaded execution in supported CPython builds.

# 15. Big-O engineering

A programming engineer should ask:

> What happens as the input grows?

Example:

```python
for employee in employees:
    if employee.id in employee_ids:
        ...
```

If `employee_ids` is a list, membership may cost O(n).

If it is a set:

```python
employee_ids = set(employee_ids)
```

membership is typically O(1) average-case.

That can turn an O(n²)-ish pattern into an O(n) average-case approach.

# 16. Profiling

Do not optimize based on intuition alone.

Use measurement:

```python
import timeit

print(
    timeit.timeit(
        "sum(range(1000))",
        number=10000
    )
)
```

For real applications, use profiling tools to find actual hotspots.

# 17. Logging

Use:

```python
import logging

logger = logging.getLogger(__name__)

logger.info("Application started")
```

rather than scattering `print()` statements through production code.

Logging supports levels, handlers and structured operational diagnostics.

# 18. Testing

Simple assertion:

```python
def add(a, b):
    return a + b

assert add(2, 3) == 5
```

Real projects should use a test framework and isolate business logic from input/output so it can be tested independently.

# 19. Security

Never execute untrusted input:

```python
eval(user_input)
exec(user_input)
```

Do not use unsafe deserialization mechanisms on untrusted data.

Validate:
- types
- ranges
- lengths
- file paths
- identifiers
- permissions

Use parameterized database queries.

Never hardcode production secrets.

# 20. Engineering principle

Advanced Python is not about knowing the most syntax.

It is about understanding:

```text
data ownership
references
state
complexity
errors
resource lifetime
concurrency
security
testability
```

That is the difference between "I can write Python" and "I can build systems with Python."
