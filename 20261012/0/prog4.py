from math import sin


def scale(a, b, A, B, x):
    return (x - a) / (b - a) * (B - A) + A


a, b, w, h = eval(input())

for i in range(h):
    x = scale(a, b, 0, h - 1, i)
    y = sin(x)
    s = scale(-1, 1, 0, w - 1, y)
    print(f"{' ' * int(s)}*")
