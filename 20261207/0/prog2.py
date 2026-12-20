class sole(type):
    def __new__(cls, edt_1, edt_2, edt_3):
        if len(edt_2) > 1:
            raise TypeError("Cannot have more than one parent")
        return super().__new__(cls, edt_1, edt_2, edt_3)


    