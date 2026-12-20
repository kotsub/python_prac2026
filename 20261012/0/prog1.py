from decimal import Decimal
from fractions import Fraction

def multiplier(x, y, Type):
    return Type(x) * Type(y)

a1, b1 = "0.1", "0.2" 

print(multiplier(a1, b1, float))
print(multiplier(a1, b1, Decimal))
print(multiplier("1/6", "2/3", Fraction))
