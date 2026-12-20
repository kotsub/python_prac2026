import sys

class Words:
    edt_1, edt_2, edt_3 = input().split()

for edt_4 in sys.stdin:
    edt_5 = edt_4.split()

    match edt_5:
        case [Words.edt_1, *edt_6] if "yes" in edt_5:
            print(1)

        case [Words.edt_2]:
            print(2)

        case [Words.edt_3, *edt_6] if edt_5[-1] == Words.edt_2:
            print(3)

        case _:
            print(0)