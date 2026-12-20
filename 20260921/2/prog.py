sum = 0
while (a := int(input())) > 0:
    sum += a
    if sum > 21:
        print(sum)
        break
else:
    print(a)
