import math
import sys

edt_1 = []
edt_2 = {}
edt_3 = {
    'stop': 1, 'store': 3, 'out': 2,
    'add': 4, 'sub': 4, 'mul': 4, 'div': 4,
    'ifeq': 4, 'ifne': 4, 'ifgt': 4,
    'ifge': 4, 'iflt': 4, 'ifle': 4
}







for edt_4 in sys.stdin:
    edt_5 = edt_4.split()
    if not edt_5:
        continue

    if edt_5[0].endswith(':'):
        edt_2[edt_5[0][:-1]] = len(edt_1)
        edt_5 = edt_5[1:]

    if edt_5 and len(edt_5) == edt_3.get(edt_5[0], 0):
        edt_1.append(edt_5)

for edt_6 in edt_1:
    if edt_6[0] in ('ifeq', 'ifne', 'ifgt', 'ifge', 'iflt', 'ifle'):
        if edt_6[3] not in edt_2:
            sys.exit()

edt_7 = {}
edt_8 = 0

while edt_8 < len(edt_1):
    edt_9 = edt_1[edt_8]
    edt_8 += 1

    if len(edt_9) == 4:
        edt_10 = edt_7.get(edt_9[1], 0.0)
        edt_11 = edt_7.get(edt_9[2], 0.0)

    match edt_9[0]:
        case 'stop':
            break
        case 'store':
            try:
                edt_7[edt_9[2]] = float(edt_9[1])
            except ValueError:
                edt_7[edt_9[2]] = 0.0
        case 'out':
            print(edt_7.get(edt_9[1], 0.0))
        case 'add' | 'sub' | 'mul' | 'div':
            try:
                if edt_9[0] == 'add':
                    edt_7[edt_9[3]] = edt_10 + edt_11
                elif edt_9[0] == 'sub':
                    edt_7[edt_9[3]] = edt_10 - edt_11
                elif edt_9[0] == 'mul':
                    edt_7[edt_9[3]] = edt_10 * edt_11
                else:
                    edt_7[edt_9[3]] = edt_10 / edt_11
            except ArithmeticError:
                edt_7[edt_9[3]] = math.inf
        case 'ifeq':
            if edt_10 == edt_11:
                edt_8 = edt_2[edt_9[3]]
        case 'ifne':
            if edt_10 != edt_11:
                edt_8 = edt_2[edt_9[3]]
        case 'ifgt':
            if edt_10 > edt_11:
                edt_8 = edt_2[edt_9[3]]
        case 'ifge':
            if edt_10 >= edt_11:
                edt_8 = edt_2[edt_9[3]]
        case 'iflt':
            if edt_10 < edt_11:
                edt_8 = edt_2[edt_9[3]]
        case 'ifle':
            if edt_10 <= edt_11:
                edt_8 = edt_2[edt_9[3]]
