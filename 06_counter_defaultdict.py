from collections import Counter, defaultdict

words = input().casefold().split()

# Counter models:
# word -> number of occurrences
frequency = Counter(words)

print(frequency)

# defaultdict(list) models:
# word_length -> list of words having that length
groups = defaultdict(list)

for word in words:
    groups[len(word)].append(word)

print(dict(groups))
