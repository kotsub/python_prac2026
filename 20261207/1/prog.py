import types


class dump(type):
    def __new__(edt_1, edt_2, edt_3, edt_4):
        def edt_5(edt_6):
            def edt_7(edt_8, *edt_9, **edt_10):
                print(f'{edt_6.__name__}: {edt_9}, {edt_10}')
                return edt_6(edt_8, *edt_9, **edt_10)
            return edt_7

        for edt_11 in edt_4:
            if isinstance(edt_4[edt_11], types.FunctionType):
                edt_4[edt_11] = edt_5(edt_4[edt_11])

        return super().__new__(edt_1, edt_2, edt_3, edt_4)




import sys

exec(sys.stdin.read())
