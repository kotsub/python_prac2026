from itertools import filterfalse

def ffn(n, seq):
    def checky(x):
        return x % n
    return filterfalse(checky, seq)

import random

print(list(ffn(5, (random.randrange(50) for i in range(100)))))