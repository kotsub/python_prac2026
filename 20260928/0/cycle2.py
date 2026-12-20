arr = []

while z := list(map(int, input().split())):
    arr.append(z)

if not all(len(row) == len(arr) for row in arr):
    print("WRONG INPUT")
else:
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            arr[i][j], arr[j][i] = arr[j][i], arr[i][j]

    for row in arr:
        print(*row)
