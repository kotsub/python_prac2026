from itertools import product

for a, b in product("abcdefgh", "12345678"):
    print(a + b, end=' ')
