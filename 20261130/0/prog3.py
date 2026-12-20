import sys

with open(sys.argv[1], "rb") as f:
    data = f.read()

middle = len(data) // 2

with open(sys.argv[2], "wb") as f:
    f.write(data[middle:] + data[:middle])