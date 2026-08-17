# 14 — PRA-1 Drills With Learning Objectives

Do not solve these by memorizing templates. For each problem, write down the data model before coding.

## Drill 1 — Employee filtering

Create:

```text
Employee
id
name
salary
```

Read N employees.

Read threshold.

Return/display employees whose salary is strictly greater than threshold, salary descending.

### Tests
- nobody qualifies
- everyone qualifies
- two equal salaries
- one employee

### Concepts
OOP, list of objects, filter, sorted, lambda.

## Drill 2 — Product category search

Create Product:

```text
id
name
price
category
```

Search category case-insensitively.

Sort by price ascending.

### Concepts
casefold, object filtering, sorting.

## Drill 3 — Student ranking

Create Student:

```text
id
name
marks
```

Only passing students.

Sort:
1. marks descending
2. name ascending

### Concepts
multiple sorting criteria.

## Drill 4 — Department salary aggregation

Produce:

```text
department → total salary
```

### Concepts
dictionary, get(), aggregation.

## Drill 5 — Word frequency

Count words ignoring case.

### Concepts
strings, dictionary, Counter.

## Drill 6 — First matching employee

Find first employee by ID.

If none exists, return None.

### Concepts
generator expression, next(), None.

## Drill 7 — Parallel records

Given names and marks in separate lists, combine them using zip().

### Concepts
zip, sorting, unpacking.

## Drill 8 — Dictionary ranking

Given:

```python
scores = {
    "A": 70,
    "B": 90,
    "C": 80
}
```

Sort descending by score.

Then explain why:

```python
key=lambda x: x[1]
```

uses the second element.

## Drill 9 — Account

Create:

```text
Account
account_number
holder
balance
```

Implement:
- deposit
- withdraw
- balance check

Reject invalid withdrawal.

### Concepts
OOP, validation, methods, return/exception contract.

## Drill 10 — Inventory

Product:

```text
id
name
price
stock
```

Implement:
- search
- low-stock filtering
- inventory value
- sort by stock

### Concepts
OOP, sum, filter, sorted.

## Drill 11 — Eligibility

Employee:

```text
id
name
salary
performance
```

Calculate bonus eligibility from a specification.

### Concepts
business-rule translation.

## Drill 12 — Library

Book:

```text
id
title
author
year
available
```

Requirements:
- title search
- case-insensitive author search
- available-only filter
- year sorting
- None when no match

### Concepts
complete PRA scenario.

## Drill 13 — Final mixed challenge

Build a mini order-processing system:

Customer
Product
Order

Requirements:
- lookup by ID
- validate stock
- calculate total
- filter orders above a value
- sort by total descending
- group totals by customer

This intentionally combines collections + OOP + functions + sorting + aggregation.
