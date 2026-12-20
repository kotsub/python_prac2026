class Doubleton(type):
    def __init__(cls, edt_1, edt_2, edt_3):
        super().__init__(edt_1, edt_2, edt_3)
        cls.edt_1 = []
        cls.edt_2 = 0

    def __call__(cls, *edt_3, **edt_4):
        if len(cls.edt_1) < 2:
            cls.edt_1.append(super().__call__(*edt_3, **edt_4))

        cls_5 = cls.edt_1[cls.edt_2]
        cls.edt_2 = 1 - cls.edt_2
        return edt_5