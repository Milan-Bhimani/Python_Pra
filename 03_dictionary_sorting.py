scores = {
    "A": 70,
    "B": 90,
    "C": 80,
}

# items() gives (key, value) pairs.
# lambda item: item[1] says:
# "use the value as the sorting key".
result = dict(
    sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )
)

print(result)
