class Undead(Exception):
    pass


class Skeleton(Undead):
    pass


class Zombie(Undead):
    pass


class Ghoul(Undead):
    pass


def necro(pon):
    pol = pon % 3
    if pol == 0:
        raise Skeleton
    elif pol == 1:
        raise Zombie
    else:
        raise Ghoul


x, y = eval(input())

for son in range(x, y):
    try:
        necro(son)
    except Skeleton:
        print("Skeleton")
    except Zombie:
        print("Zombi")
    except Undead:
        print("Generic Undead")