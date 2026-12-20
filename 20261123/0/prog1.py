def isint(func):
    def wrapper(*args, **kwargs):
        for value in (*args, *kwargs.values()):
            if not isinstance(value, int):
                raise TypeError("Все аргументы должны быть int")
        return func(*args, **kwargs)
    return wrapper

@isint
def add(a, b):
	return a + b
