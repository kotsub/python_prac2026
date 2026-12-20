import sys

edt_1 = sys.stdin.buffer.read()
edt_2 = edt_1[1:]
edt_3 = edt_1[0]
edt_4 = []
edt_5 = len(edt_2)

for edt_6 in range(edt_3):
    edt_7 = round(edt_6 * edt_5 / edt_3)
    edt_8 = round((edt_6 + 1) * edt_5 / edt_3)
    edt_4.append(edt_2[edt_7:edt_8])

edt_4.sort()
sys.stdout.buffer.write(edt_1[:1] + b"".join(edt_4))