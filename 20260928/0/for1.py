arr = []

while(z := list(map(int, input().split()))):
	arr.append(z)
	
for i in range(len(arr[-1])):
	for j in range(i+1, len(arr[-1])):
		arr[i][j], arr[j][i] = arr[j][i], arr[i][j]

for i in range(len(arr[0])):
	for j in range(len(arr[-1])):
		print(arr[i][j], end = ' ')
	print()
