edt_1 = eval(input())

match edt_1:
    case tuple([int() as edt_2, *edt_3]):
        print(edt_2)
    case tuple([*edt_2, str() as edt_3]):
        print(edt_3)