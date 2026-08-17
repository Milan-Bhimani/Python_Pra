# 02 — Strings: The Complete Practical Model

## WHY

Most PRA scenario problems contain names, categories, IDs, descriptions or commands. String processing therefore appears constantly.

## WHAT

A string is an immutable sequence of Unicode characters.

```python
name = "Python"
```

Because strings are sequences, they support indexing and slicing.

## Indexing

```python
text = "Python"

print(text[0])   # P
print(text[-1])  # n
```

Indexing starts at zero.

## Slicing

```python
text[start:stop:step]
```

The `stop` position is excluded.

```python
text[1:4]
```

means positions 1, 2 and 3.

Useful forms:

```python
text[:4]      # first four
text[4:]      # from index 4
text[-3:]     # last three
text[::-1]    # reverse
```

## Immutability

This fails:

```python
text[0] = "p"
```

because strings cannot be modified in place.

Instead:

```python
text = "p" + text[1:]
```

or use methods that return a new string.

## Important methods and what they mean

### lower / upper

```python
name.lower()
name.upper()
```

They return new strings.

### casefold

```python
a.casefold() == b.casefold()
```

Use this when you need case-insensitive matching. It is designed for caseless Unicode comparisons more thoroughly than `lower()`.

For ordinary English PRA input, `lower()` is usually sufficient, but `casefold()` is the stronger concept.

### strip

```python
text.strip()
```

Removes leading/trailing whitespace.

It does not remove whitespace from the middle.

### split

```python
sentence.split()
```

Turns text into a list.

```text
"Python is useful"
        ↓
["Python", "is", "useful"]
```

With a delimiter:

```python
"a,b,c".split(",")
```

### join

`join()` is called on the separator:

```python
", ".join(["A", "B", "C"])
```

produces:

```text
A, B, C
```

Important: elements must be strings.

For numbers:

```python
" ".join(map(str, [1, 2, 3]))
```

### replace

```python
text.replace("old", "new")
```

Returns a new string.

### find

```python
text.find("py")
```

returns the first index or `-1`.

### count

```python
text.count("a")
```

counts occurrences according to the method's matching rules.

### startswith / endswith

```python
filename.endswith(".csv")
```

## Validation methods

```python
text.isalpha()
text.isdigit()
text.isalnum()
text.isspace()
text.islower()
text.isupper()
```

Be careful: these methods answer specific questions. For example, `isdigit()` is about digit characters, not "can this arbitrary string be safely converted to every numeric format?"

## f-strings

Instead of:

```python
name = "Milu"
salary = 50000
print("Name: " + name + ", Salary: " + str(salary))
```

use:

```python
print(f"Name: {name}, Salary: {salary}")
```

Formatting:

```python
price = 1234.5678
print(f"{price:.2f}")
```

## PRA examples

### Case-insensitive employee search

```python
target = input().strip().casefold()

for employee in employees:
    if employee.name.strip().casefold() == target:
        print(employee.name)
```

### Remove spaces

```python
clean = text.replace(" ", "")
```

### Count words

```python
words = input().split()
print(len(words))
```

### Build output

```python
output = ", ".join(names)
print(output)
```

## Common mistakes

- forgetting strings are immutable
- forgetting `split()` returns a list
- calling `join()` on the wrong object
- using `==` without normalizing case when the specification says case-insensitive
- using `strip()` expecting it to remove every internal space
