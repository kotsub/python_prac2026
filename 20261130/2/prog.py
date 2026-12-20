import sys

edt_1 = sys.stdin.buffer.read().decode("utf-8", "replace")
edt_2 = edt_1.encode("latin1", "replace")
edt_3 = edt_2.decode("cp1251", "replace")
edt_3 = edt_3.replace("\ufffd", "?")

sys.stdout.buffer.write(edt_3.encode("utf-8"))