s = input().strip()
s = s[1:-1]
arr = [int(i) for i in s.split(",")]

print(', '.join([str(i) for i in arr]))