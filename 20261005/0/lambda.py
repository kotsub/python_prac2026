print(sorted(map(int, input().split(",")), key=lambda x: (x ** 2) % 100))
