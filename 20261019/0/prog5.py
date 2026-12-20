from collections import Counter

text = input()
words = text.split()

counts = Counter(words)

print(dict(counts)) # или просто print(counts)
