# 00 — Python From the Ground Up: Language, Runtime and Execution

## WHY: Why does Python need a runtime?

When you write:

```python
x = 10
print(x + 5)
```

the computer does not directly understand Python syntax. The operating system ultimately runs machine instructions, while Python source code is a higher-level description of what you want.

A Python implementation therefore needs machinery that can:

- read Python source
- understand its grammar
- turn it into an executable representation
- create Python objects
- manage memory
- perform operations
- handle exceptions
- call functions
- interact with the operating system

This machinery is the **Python runtime**.

## WHAT: Python vs CPython

Python is a language specification and ecosystem.

CPython is the most common implementation of that language.

Other implementations exist, such as PyPy. Therefore, statements about internal execution should be understood as **CPython behavior unless stated otherwise**.

## HOW: What happens to a `.py` file?

Consider:

```python
name = "Milu"
print(name)
```

Conceptually:

```text
Python source
    ↓
tokenization / parsing
    ↓
syntax structure
    ↓
compiled bytecode
    ↓
Python virtual machine
    ↓
Python objects and operations
```

CPython compiles source into bytecode before executing it. Bytecode is not machine code. It is an intermediate instruction format used by the CPython runtime.

You can inspect bytecode:

```python
import dis

def add(a, b):
    return a + b

dis.dis(add)
```

The exact bytecode instructions can change between Python versions. Never build application logic around a particular bytecode listing.

## Everything is an object

This is one of the most important ideas in Python.

```python
x = 10
```

It is more accurate to think:

```text
name x ─────→ integer object 10
```

The name is not a box permanently containing an integer type.

This explains:

```python
x = 10
x = "hello"
```

The name `x` is rebound to another object.

## Identity and equality

```python
a = [1, 2]
b = [1, 2]

print(a == b)
print(a is b)
```

Output:

```text
True
False
```

`==` asks:

> Do these objects compare as equal?

`is` asks:

> Are these references pointing to the same object?

Use `is` mainly for singleton identity checks:

```python
if value is None:
    ...
```

Do not write:

```python
if value == None:
```

when `is None` expresses the intent.

## References and aliasing

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a)
```

Output:

```text
[1, 2, 3, 4]
```

Why?

```text
        ┌───────────────┐
a ─────→│ list object   │
        │ [1,2,3,4]     │
b ─────→│               │
        └───────────────┘
```

`b = a` does not copy the list.

To create a separate outer list:

```python
b = a.copy()
```

## Function execution

```python
def add(a, b):
    result = a + b
    return result

answer = add(2, 3)
```

When `add()` is called, Python creates an execution frame containing the function's local state.

Conceptually:

```text
global frame
    ↓ calls add()
function frame
    a = 2
    b = 3
    result = 5
    ↓
return 5
    ↓
function frame disappears
```

This is why local variables normally do not remain accessible after a function returns.

## PRA-1 connection

You do not need to memorize bytecode.

You **do** need the consequences:

- `input()` produces strings
- variables refer to objects
- mutable objects can be changed through aliases
- function locals have scope
- exceptions interrupt normal control flow
- classes create objects
- Python's dynamic typing means type errors can appear at runtime
