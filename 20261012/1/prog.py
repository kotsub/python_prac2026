from fractions import Fraction 


def parse(tmp):
    if isinstance(tmp, Fraction):
        return tmp
    if isinstance(tmp, int):
        return Fraction(tmp)
    if isinstance(tmp, float):
        return Fraction(tmp).limit_denominator()
    tmp = str(tmp).strip()
    if "/" in tmp:
        tmp = tmp.split("/")
        return Fraction(int(tmp[0]), int(tmp[1]))

def calc_poly(deg, *args, x):
    coeffs = [Fraction(str(c)) for c in args]
    res = coeffs[0]
    for i in range(1, deg + 1):
        res = res * x + coeffs[i]
    return res


buffer = eval(input())
s = parse(buffer[0])
w = parse(buffer[1])
deg_A = buffer[2]
poly_A = [parse(buffer[3 + i]) for i in range(deg_A + 1)]
idx_B = 3 + deg_A + 1
deg_B = buffer[idx_B]
poly_B = [parse(buffer[idx_B + 1 + i]) for i in range(deg_B + 1)]

A_x = calc_poly(deg_A, *poly_A, x=s)
B_x = calc_poly(deg_B, *poly_B, x=s)
if B_x == 0:
    print(False)
else:
    print(A_x / B_x == w)