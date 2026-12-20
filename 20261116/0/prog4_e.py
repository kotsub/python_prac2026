def div(a, b, eps):
	if abs(b) < eps:
		raise ZeroDivisionError
	return a / b

print(div(6, 2, 2))

try:
	div(6, -0.01, 0.1)
except ZeroDivisionError:
	print("ZeroDivisionError")
