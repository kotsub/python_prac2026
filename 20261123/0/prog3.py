class istype:
    def __init__(self, typ):
        self.typ = typ

    def __call__(self, func):
        def newfun(*args, **kwargs):
            for value in (*args, *kwargs.values()):
                if not isinstance(value, self.typ):
                    raise TypeError("Неверный тип аргумента")
            return func(*args, **kwargs)
        return newfun


@istype(int)
def fun(a, b):
    return a * 2 + b


print(fun(2, 3))     # 7

try:
    fun(2, 3.5)
except TypeError:
    print("Неверный тип")
