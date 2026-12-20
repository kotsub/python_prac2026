def travel(n):
    for p in range(n):
        yield "По кочкам"
    return "И в яму"

def travelwrap(n):
    res = yield from travel(n)
    yield res 



for r in travelwrap(4):
    print(r)