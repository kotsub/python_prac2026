class Num:
    def __get__(self, kto, otkuda=None):
        if kto is None:
            return self
        return kto.__dict__.get(self, 0)

    def __set__(self, kto, chto):
        if not hasattr(chto, "real"):
            chto = len(chto)
        kto.__dict__[self] = chto




import sys
exec(sys.stdin.read())
