# 09 — Object-Oriented Python: Deep Understanding for PRA-1

## WHY

A scenario may describe multiple real entities:

```text
Employee
Product
Student
Book
Account
Order
```

Each entity has:
- data
- behavior

A class packages these together.

## WHAT: Class vs object

A class is a definition.

```python
class Employee:
    ...
```

An object is an instance created from that definition.

```python
employee = Employee(...)
```

Think:

```text
class Employee
      │
      ├── object #1
      ├── object #2
      └── object #3
```

## __init__

```python
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary
```

When:

```python
e = Employee(101, "Milu", 50000)
```

Python creates an object and calls `__init__` to initialize it.

## What is self?

Inside:

```python
def is_high_salary(self):
    return self.salary > 35000
```

`self` refers to the particular object making the call.

```python
e1.is_high_salary()
e2.is_high_salary()
```

The same method can operate on different objects because each call receives a different instance as `self`.

Conceptually:

```python
e1.is_high_salary()
```

is similar to:

```python
Employee.is_high_salary(e1)
```

This is why forgetting `self` causes method-definition errors.

## Instance attributes

```python
self.name = name
```

Each object gets its own value.

```text
e1.name → "Milu"
e2.name → "Rahul"
```

## Class attributes

```python
class Employee:
    company = "Example Ltd"
```

The attribute belongs to the class unless overridden on an instance.

Use class attributes for data genuinely shared across instances.

## Methods

```python
class Employee:
    def __init__(self, salary):
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12
```

The method is behavior associated with the object.

## Encapsulation conventions

Python does not enforce private fields like some languages.

```python
self._salary
```

means:

> internal/protected-by-convention.

Double underscore:

```python
self.__salary
```

uses name mangling.

It is not a security boundary.

## Inheritance

```python
class Manager(Employee):
    ...
```

A Manager is an Employee and can inherit behavior.

## super()

```python
class Manager(Employee):
    def __init__(self, employee_id, name, salary, team_size):
        super().__init__(employee_id, name, salary)
        self.team_size = team_size
```

`super()` lets the subclass use inherited behavior without directly hardcoding the parent implementation's class name.

## Overriding

```python
class Employee:
    def role(self):
        return "Employee"

class Manager(Employee):
    def role(self):
        return "Manager"
```

The subclass provides its own implementation.

## Polymorphism

```python
people = [
    Employee(...),
    Manager(...)
]

for person in people:
    print(person.role())
```

The caller does not need to know exactly which subclass it received. It asks for `role()` and the object's implementation responds.

## Special methods

### __str__

Controls a human-readable string representation.

```python
def __str__(self):
    return f"{self.name}: {self.salary}"
```

### __repr__

Intended to be a more developer-oriented representation.

### __len__

Allows:

```python
len(object)
```

if implemented.

### __eq__

Controls equality behavior.

### Ordering methods

Methods such as `__lt__` can define ordering behavior, though for PRA it is usually simpler to provide a `key=` function to `sorted()`.

## Dataclass

For mostly data-oriented objects:

```python
from dataclasses import dataclass

@dataclass
class Employee:
    employee_id: int
    name: str
    salary: float
```

Python generates common methods such as an initializer and representation.

## PRA master pattern

```python
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def eligible(self, threshold):
        return self.salary > threshold


n = int(input())
employees = []

for _ in range(n):
    employee_id = int(input())
    name = input()
    salary = float(input())

    employees.append(
        Employee(employee_id, name, salary)
    )

threshold = float(input())

result = sorted(
    [e for e in employees if e.eligible(threshold)],
    key=lambda e: e.salary,
    reverse=True
)
```

Understand this as:

```text
read records
    ↓
construct objects
    ↓
store objects in list
    ↓
call behavior / inspect attributes
    ↓
filter
    ↓
sort
    ↓
output
```

## Common PRA mistakes

- forgetting `self`
- using class attributes where instance attributes are required
- putting input/output in the wrong method
- printing when the specification expects return
- sorting objects without specifying a key
- comparing strings without normalization
- constructing the object with arguments in the wrong order
