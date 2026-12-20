def subtract(a, b):
    if isinstance(a, set):
        return [i for i in a if i not in b]
    if isinstance(a, tuple):
        tmp = set(b)
        return tuple([x for x in a if x not in tmp])
    if isinstance(a, list):
            return [x for x in a if x not in b]
    return a - b

a, b = eval(input())
res = subtract(a, b)
print(res)