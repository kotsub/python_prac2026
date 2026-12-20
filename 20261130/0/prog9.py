import binascii
import sys
from io import BytesIO
from pathlib import Path


def dump(f):
    while True:
        data = f.read(16)
        if not data:
            break
        print(binascii.hexlify(data, b" ").decode("ascii"))


if len(sys.argv) == 1:
    dump(sys.stdin.buffer)
else:
    path = Path(sys.argv[1])
    if path.exists():
        with path.open("rb") as f:
            dump(f)
    else:
        with BytesIO(sys.argv[1].encode("utf-8")) as f:
            dump(f)