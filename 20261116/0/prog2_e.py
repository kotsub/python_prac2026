while True:
	try:
		number = int(input())
	except ValueError:
		print("Это не целое число")
	else:
		print("Спасибо")
		break
