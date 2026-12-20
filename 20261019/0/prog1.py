import sys
from timeit import Timer

snip = sys.argv[1] if len(sys.argv) > 1 else "pass"

t = Timer(snip)
num, tim = t.autorange()

print(f"{num} loops / {tim} seconds = {tim / num} seconds per loop")
