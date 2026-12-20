import math

layers = []
try:
    while layer := input():
        layers.append(layer)
except EOFError:
    pass

h, w = len(layers), len(layers[0])

gas = sum(1 if '.' in i else 0 for i in layers) * (w - 2)
liq = sum(1 if '~' in i else 0 for i in layers) * (w - 2)
total = gas + liq

w_new, h_new = h - 2, w - 2
layers_liq = min(math.ceil(liq / w_new), h_new)
layers_gas = h_new - layers_liq

print('#' * (w_new + 2))
for i in range(h_new):
    print('#' + ('.' if i < layers_gas else '~') * w_new + '#')
print('#' * (w_new + 2))

m = max(gas, liq) or 1
gas_len = round(gas / m * 20)
liq_len = round(liq / m * 20)

gas_frac = f"{gas}/{total}"
liq_frac = f"{liq}/{total}"
pad = max(len(gas_frac), len(liq_frac))

print(f"{'.' * gas_len:<20} {gas_frac:>{pad}}")
print(f"{'~' * liq_len:<20} {liq_frac:>{pad}}")