names = ["Amit", "Milu", "Rahul"]
raw_scores = ["80", "95", "70"]

# map() converts each string score into an integer.
scores = list(map(int, raw_scores))

# zip() pairs corresponding values.
# enumerate() adds an index.
for rank, (name, score) in enumerate(
    zip(names, scores),
    start=1,
):
    print(rank, name, score)
