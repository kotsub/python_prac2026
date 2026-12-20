from math import sin


def scale(a, b, A, B, x):
    return (x - a) / (b - a) * (B - A) + A


w = int(input("Ширина: "))
h = int(input("Высота: "))
x_min = float(input("X от: "))
x_max = float(input("X до: "))
screen = [[" "] * w for _ in range(h)]

for col in range(w):
    x = scale(0, w - 1, x_min, x_max, col)
    y = sin(x)
    row = round(scale(-1, 1, h - 1, 0, y))
    screen[row][col] = "*"

print("\n".join("".join(line) for line in screen))
