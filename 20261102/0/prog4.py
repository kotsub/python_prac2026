



from itertools import dropwhile, islice

def sums():
    summy = 0
    county = 1
    while True:
        summy +=1 / county ** 2
        yield summy
        county += 1


def skippy(x):
    return x <= 1.6

for r in islice(dropwhile(skippy, sums()), 10):
    print(r)