#!/usr/bin/env python3
import string
from timeit import Timer

glas = set("aeuio")
sogl = set(string.ascii_lowercase) - glas

def chk(text):
    return len(text & glas), len(text & sogl)

text = input()
stext = set(text)

t = Timer("chk(stext)", globals=globals())
num, tim = t.autorange()

print(f"{num} loops / {tim} seconds = {tim / num} seconds per loop")
