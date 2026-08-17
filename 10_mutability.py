# Assignment binds another name to the same list.
a = [1, 2, 3]
b = a

b.append(4)

print(a)  # [1, 2, 3, 4]
print(b)  # [1, 2, 3, 4]

# copy() creates a separate outer list.
c = a.copy()
c.append(5)

print(a)  # unchanged by c.append()
print(c)
