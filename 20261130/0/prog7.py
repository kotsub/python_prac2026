import struct
import sys

size = struct.calcsize("@f3si")

with open(sys.argv[1], "rb") as fin, open(sys.argv[2], "wb") as fout:
    while True:
        data = fin.read(size)
        if not data:
            break
        row = struct.unpack("@f3si", data)
        fout.write(struct.pack("!f3si", *row))