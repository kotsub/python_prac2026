class Omnibus:
    _counts = {}

    def __init__(self):
        object.__setattr__(self, "_set", set())

    def __setattr__(self, name, value):
        if name not in self._set:
            self._set.add(name)
            Omnibus._counts[name] = Omnibus._counts.get(name, 0) + 1

    def __getattr__(self, name):
        return Omnibus._counts.get(name, 0)

    def __delattr__(self, name):
        if name in self._set:
            self._set.remove(name)
            Omnibus._counts[name] -= 1
            if not Omnibus._counts[name]:
                del Omnibus._counts[name]


import sys
exec(sys.stdin.read())
