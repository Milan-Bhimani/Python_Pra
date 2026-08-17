# 17 — Final PRA-1 Revision Strategy

## Stage 1 — Syntax fluency

You should be able to write without searching:

```text
variables
input
if
for
while
function
return
```

## Stage 2 — Data structures

You should know when to choose:

```text
list   → ordered mutable sequence
tuple  → ordered immutable record
set    → unique membership
dict   → key-value lookup
```

Do not memorize methods independently. Understand what data structure problem each method solves.

## Stage 3 — Python idioms

Master:

```text
enumerate
zip
map
filter
sorted
lambda
comprehensions
any
all
sum
min
max
next
```

For every one, explain the input → transformation → output pipeline in words.

## Stage 4 — OOP

You should be able to build:

```python
class Employee:
    def __init__(...):
        ...

    def method(...):
        ...
```

without hesitation.

Then handle:

```text
list of objects
filter objects
sort objects
search objects
aggregate object attributes
```

## Stage 5 — Scenario translation

For every question, write:

```text
Entities:
Attributes:
Methods:
Input:
Processing:
Sorting:
Output:
Edge cases:
```

Only then code.

## Stage 6 — Timed drills

For each problem:

1. Read the entire statement.
2. Identify exact input order.
3. Identify types.
4. Identify classes.
5. Identify attributes.
6. Identify required methods.
7. Translate business rules into comparisons.
8. Choose data structures.
9. Implement.
10. Test sample.
11. Test edge cases.
12. Remove debugging output.

## Edge-case checklist

Test:

```text
zero records, if allowed
one record
no matches
all matches
duplicate values
equal sort keys
uppercase/lowercase
zero
negative values, if permitted
empty strings, if permitted
missing dictionary keys
```

## Final readiness test

You are ready when you can see:

```text
"Find all employees with salary > 35,000,
sort descending by salary,
ignore case in name matching"
```

and immediately think:

```python
[
    e for e in employees
    if e.salary > 35000
]

sorted(
    ...,
    key=lambda e: e.salary,
    reverse=True
)

e.name.casefold() == target.casefold()
```

without needing to search syntax.

That is the target: **understand the pattern, not memorize the answer.**
