def istype(typ):
    def decorator(func):
        def newfun(*args, **kwargs):
            for value in (*args, *kwargs.values()):
                if not isinstance(value, typ):
                    raise TypeError("Неверный тип аргумента")
            return func(*args, **kwargs)
        return newfun
    return decorator


@istype(str)
def concat(a, b):
    return a + b


print(concat("Py", "thon"))     # Python

try:
    concat("Py", 3)
except TypeError:
    print("Неверный тип")
