inf = input()
ans = set()

for i in range(len(inf) - 1):
    pair = inf[i:i + 2]
    if pair.isalpha():
        ans.add(pair.lower())

print(len(ans))