def Pareto(*args):

    res = [] 

    for i, p1 in enumerate(args):
        flag = False
        a1, a2 = p1
        for j, p2 in enumerate(args):
            b1, b2 = p2
            if i==j:
                continue

            if a1 <= b1 and a2 <= b2 and (a1 < b1 or a2 < b2):
                flag = True
                break

        if not flag:
            res.append(p1)


    return tuple(res)

buffer = eval(input())
result = Pareto(*buffer)
print(result) 