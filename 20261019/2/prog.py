n = int(input())
freq = {}



while True:
    try:
        s = input()
    except EOFError:
        break
    if s == "":
        break
    clean_s = ""
    for c in s:
        if c.isalpha():
            clean_s += c.lower()
        else:
            clean_s += " "
    for part in clean_s.split():
        if len(part) == n:
            if part not in freq:
                freq[part] = 0
            freq[part] += 1
if freq:
    best = max(freq.values())
    ans = []
    for part in freq:
        if freq[part] == best:
            ans.append(part)
    ans.sort()
    print(*ans)