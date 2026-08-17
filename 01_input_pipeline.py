# Demonstrates the complete PRA input pipeline.

# Suppose input is:
# 10 20

# input() reads the entire line as text.
a, b = map(int, input().split())

# split() created ["10", "20"].
# map(int, ...) converts each item when consumed.
# unpacking assigns the two converted values.

print(a + b)
