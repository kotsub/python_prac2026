import sys
import struct

edt_1 = sys.stdin.readline().rstrip("\r\n")

try:
    with open(edt_1, "rb") as edt_2:
        edt_3 = edt_2.read(44)
    edt_4 = struct.unpack("<4sI4s4sIHHIIHH4sI", edt_3)
except (OSError, ValueError, struct.error):
    print("NO")
else:
    if (edt_4[0] != b"RIFF" or edt_4[2] != b"WAVE"
            or edt_4[3] != b"fmt " or edt_4[11] != b"data"):
        print("NO")
    else:
        print(f"Size={edt_4[1]}, Type={edt_4[5]}, "
              f"Channels={edt_4[6]}, Rate={edt_4[7]}, "
              f"Bits={edt_4[10]}, Data size={edt_4[12]}")