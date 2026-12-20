num = eval(input())

if num % 2 == 0 and num % 25 == 0:
	a = "+"
else:
	a = "-"
if num % 2 == 1 and num % 25 == 0:
	b = "+"
else:
	b = "-"
if num % 8 == 0:
	c = "+"
else:
	c = "-"

print("A", a, "B", b, "C", c, sep=' ')
