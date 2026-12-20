a, b = eval(input())
print([i for i in range(a, b) if i > 1 and all(i % d for d in range(2, int(i**0.5) + 1))])