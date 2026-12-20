s = input().strip()
s = s[1:-1]
arr = [int(i) for i in s.split(",")]

for i in range(len(arr)):
    for j in range(len(arr) - i - 1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print(', '.join([str(i) for i in arr]))