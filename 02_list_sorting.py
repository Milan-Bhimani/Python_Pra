numbers = [50, 10, 40, 20]

# sorted() returns a NEW list.
ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)

# The original list is unchanged.
print(numbers)
print(ascending)
print(descending)

# sort() modifies the list itself.
numbers.sort(reverse=True)
print(numbers)
