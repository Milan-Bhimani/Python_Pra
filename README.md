# Python PRA-1 Mastery Pack — Deep Edition

This edition is intentionally different from a syntax cheat sheet.

The goal is **understanding**. For every important concept, the material explains:

1. **WHY** the feature exists and what problem it solves.
2. **WHAT** the feature actually is.
3. **HOW** Python evaluates it internally and what happens step by step.
4. **EXAMPLE** with code and expected behavior.
5. **SHORTCUT / IDIOM** where Python gives a cleaner way.
6. **COMMON MISTAKES** and why they happen.
7. **PRA-1 CONNECTION** showing how the idea combines with other features.

## Study rule

Do not memorize code before understanding the data flowing through it.

For example, do not memorize:

```python
a, b = map(int, input().split())
```

Understand the pipeline:

```text
input()
  ↓
"10 20"                         string
  ↓
split()
  ↓
["10", "20"]                    list of strings
  ↓
map(int, ...)
  ↓
lazy integer conversion
  ↓
unpacking
  ↓
a = 10, b = 20
```

That understanding survives when the assessment changes the input format.

## Priority

### Tier 1: PRA survival
- input/output
- variables and types
- conditions and loops
- strings
- lists
- dictionaries
- sets
- functions
- lambda
- sorted/sort
- comprehensions
- enumerate
- zip
- map/filter
- classes, self, __init__, methods
- lists of objects
- filtering/searching/sorting objects
- exact output

### Tier 2: Strong Python
- tuples/frozensets
- exceptions
- modules
- Counter/defaultdict/deque
- generators
- iterators
- dataclasses
- unpacking
- any/all
- key functions

### Tier 3: Engineering depth
- object model
- references and identity
- mutability
- copy/deepcopy
- scopes and closures
- decorators
- context managers
- descriptors/properties
- typing
- async
- threading/processes
- CPython runtime
- memory management
- GIL/free-threaded Python concept
- profiling and testing
- security

Do Tier 3 for understanding, not because PRA-1 expects you to recite CPython internals.
