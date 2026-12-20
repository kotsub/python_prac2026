import sys

with open(sys.argv[1], encoding="utf-8") as f:
    lines = f.read().splitlines()

lines.sort()

with open(sys.argv[2], "w", encoding="utf-8") as f:
    for line in lines:
        print(line, file=f)