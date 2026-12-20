import binascii
import sys

with open(sys.argv[1], "rb") as f:
    while True:
        data = f.read(16)
        if not data:
            break
        print(binascii.hexlify(data, b" ").decode("ascii"))