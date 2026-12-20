from itertools import product
print(*filter(lambda word: word.count("TOR") == 2, map("".join, product("ORT", repeat=int(input())))), sep=", ")