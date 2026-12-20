from itertools import islice, tee
from collections import deque


def slide(seq, n):
    if n <= 0:
        return

    it = iter(seq)
    wndw = deque(islice(it, n))

    while wndw:
        yield from wndw
        wndw.popleft()
        wndw.extend(islice(it, 1))


import sys
exec(sys.stdin.read())