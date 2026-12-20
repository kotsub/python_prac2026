from decimal import Decimal, getcontext


def esum(N, one):
    result = one
    tmp = one
    for n in range(1, N + 1):
        tmp = tmp / n
        result += tmp
    return result


print(f"N=10 : {esum(10, 1.0)}")
print(f"N=100: {esum(100, 1.0)}")

N = int(input("Size: "))

print("prec по умолчанию (28):")
print(esum(N, Decimal(1)))

getcontext().prec = 100
print("prec = 100:")
print(esum(N, Decimal(1)))
