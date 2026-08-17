# 16 — Security and Common Mistakes

## Why security belongs in Python basics

A language feature is not automatically safe because Python makes it easy to use.

The same dynamic features that make Python convenient can become dangerous when input is untrusted.

## eval / exec

Never execute arbitrary user input:

```python
eval(input())
```

This can execute attacker-controlled expressions.

Likewise:

```python
exec(input())
```

can execute arbitrary Python code.

## Deserialization

Do not blindly deserialize untrusted data using mechanisms that can instantiate arbitrary Python objects.

Prefer safe, constrained formats such as JSON when appropriate.

## Input validation

If an API expects an age:

```python
age = int(value)

if not 0 <= age <= 150:
    raise ValueError("Invalid age")
```

Validation should happen at the boundary.

## Secrets

Never:

```python
PASSWORD = "my_real_password"
API_KEY = "real-key"
```

Use environment variables or a proper secret-management mechanism.

## SQL

Do not construct SQL using string concatenation:

```python
query = "SELECT * FROM users WHERE id = " + user_id
```

Use parameterized queries through the database driver/ORM.

## File paths

Never blindly concatenate untrusted user paths and assume they are safe.

Validate allowed directories and normalize paths where required.

## Common PRA mistakes

### Input type

```python
age = input()
```

means age is a string.

### sort

Wrong:

```python
result = numbers.sort()
```

Correct:

```python
numbers.sort()
```

or:

```python
result = sorted(numbers)
```

### Equality

Wrong when comparing values:

```python
a is b
```

Usually:

```python
a == b
```

### Case sensitivity

```python
"Amit" == "amit"
```

is false.

Use:

```python
a.casefold() == b.casefold()
```

when required.

### Return vs print

```python
print(value)
```

does not make the value available to the caller.

```python
return value
```

does.

### Empty results

If a problem says return `None`, do exactly that.

Do not invent a custom message.

### Exact output

Automated assessment systems compare output according to their rules.

Avoid:

```python
print("Debug:", result)
```

in the final submission.

### Modifying during iteration

Avoid:

```python
for item in items:
    if condition(item):
        items.remove(item)
```

Prefer constructing the desired result:

```python
items = [
    item
    for item in items
    if not condition(item)
]
```

### Overengineering

Do not introduce:
- unnecessary classes
- unnecessary inheritance
- complicated decorators
- metaprogramming

when a straightforward function solves the problem.

Good engineering is not maximum complexity.
