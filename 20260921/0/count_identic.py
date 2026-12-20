count = 0
i = 1
while True:
    tmp = eval(input())
    if tmp == 0:
        break
    if tmp == i:
        count += 1
    i += 1
print(count)
