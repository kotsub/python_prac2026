
import sys

for edt_1 in sys.stdin:
    match edt_1.split():
        case ["mov", edt_2, edt_3]:
            print("moving " + edt_3 + " to " + edt_2)

        case [("push" | "pop") as edt_2, *edt_3] if edt_3:
            print(edt_2 + "ing " + " ".join(edt_3))

        case [edt_2, edt_3]:
            print("making " + edt_2 + " with " + edt_3)

        case _:
            print("Parse error")