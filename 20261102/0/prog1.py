def sums():
    summy = 0
    county = 1
    while True:
        summy +=1 / county ** 2
        yield summy
        county += 1


"""g = sums()
for k in range(5):
    print(next(g))"""