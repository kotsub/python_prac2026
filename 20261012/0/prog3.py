line = input()

tmp = line.split()

surname, name, xlam1, xlam2, city = tmp

result = ", ".join([city, name, surname])

print(result)
