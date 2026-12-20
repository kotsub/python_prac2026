expr = input()
a, b = map(int, input().replace(',', ' ').split())

print(eval(expr, {"x": a, "y": b}))
print(eval(expr, {"x": b, "y": a}))
