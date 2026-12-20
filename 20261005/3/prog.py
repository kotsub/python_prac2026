from math import * 


def Calc(s, t, u):
    def f(x):
        a = eval(s, globals(), {"x": x})

        b = eval(t, globals(), {"x": x})

        c = eval(u, globals(), {"x" : a, "y" : b})

        return c

    return f

f = Calc(*eval(input()))
print(f(eval(input())))