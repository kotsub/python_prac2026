n = eval(input())
i = 0
while i < 3:
	j = 0
	line = ""
	while j < 3:
		check_sum = (n+i)*(n+j)
		if (check_sum % 10 + check_sum // 10) == 6:
			check_sum = ":=)"
		line = line + str(n+i) + " * " + str(n+j) + " = " + str(check_sum)
		if (j != 3):
			line = line + " "
		j = j + 1
	i = i + 1
	print(line)

		
