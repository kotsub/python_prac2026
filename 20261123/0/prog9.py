import timeit


def get_set_delete(obj):
    obj.x = "val"    # Запись
    obj.x            # Чтение
    del obj.x        # Удаление


def test_T():
    get_set_delete(Trad())


def test_S():
    get_set_delete(Slotter())


trad_time = min(
    timeit.repeat(test_T, number=100_000, repeat=5)
)

slot_time = min(
    timeit.repeat(test_S, number=100_000, repeat=5)
)

print("Время Trad:", trad_time)
print("Время Slotter:", slot_time)
print("Отношение времён:", trad_time / slot_time)
