trad_list = [Trad() for _ in range(1000)]
slot_list = [Slotter() for _ in range(1000)]

trad_size = asizeof.asizeof(trad_list)
slot_size = asizeof.asizeof(slot_list)

print("Список Trad:", trad_size)
print("Список Slotter:", slot_size)
print("Отношение размеров:", trad_size / slot_size)
