from collections import Counter
from timeit import Timer

def count_with_dict(words):
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

def count_with_counter(words):
    return Counter(words)

text = input()
words = text.split()

t1 = Timer("count_with_dict(words)", globals=globals())
num1, time1 = t1.autorange()

t2 = Timer("count_with_counter(words)", globals=globals())
num2, time2 = t2.autorange()

print(f"dict:    {time1 / num1 * 1e6:.3g} usec")
print(f"Counter: {time2 / num2 * 1e6:.3g} usec")
