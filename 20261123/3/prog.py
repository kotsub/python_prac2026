class Vowel:
    __slots__ = tuple("aouiey")

    def __init__(self, **meshok):
        for bukva in meshok:
            setattr(self, bukva, meshok[bukva])

    def __str__(self):
        kuski = []
        for bukva in sorted(self.__slots__):
            if hasattr(self, bukva):
                kuski.append(f"{bukva}: {getattr(self, bukva)}")
        return ", ".join(kuski)

    answer = property(lambda ya: 42)

    full = property(
        lambda ya: all(hasattr(ya, bukva) for bukva in ya.__slots__),
        lambda ya, pustota: None
    )




import sys
exec(sys.stdin.read())
