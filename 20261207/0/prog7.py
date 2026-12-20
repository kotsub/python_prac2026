from inspect import get_annotations

class C:
    a: int

    def __init__(self, edt_1):
        edt_2 = get_annotations(type(self), eval_str=True)["a"]

        if type(edt_1) is not edt_2:
            raise TypeError("Неверный тип")

        self.a = edt_1