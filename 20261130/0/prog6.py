import random
import struct
import sys

with open(sys.argv[1], "wb") as f:
    for i in range(10):
        x = random.random()
        y = bytes(random.sample(range(5), 3))
        z = random.randrange(10000)
        f.write(struct.pack("@f3si", x, y, z))