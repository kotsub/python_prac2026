while (line := input()) != "":
    tmp = int(line)
    if tmp == 13:
        print("13 DETECTED")
        break
    elif tmp % 2 == 0:
        print(tmp)
else:
    print("Congrats there is no num 13 among nums")
