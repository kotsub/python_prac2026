class Triangle:
    def __init__(self, a, b, c):
        a, b, c = tuple(a), tuple(b), tuple(c)
        signed_double_area = self._cross(a, b, c)
        self._double_area = abs(signed_double_area)

        if signed_double_area < 0:
            b, c = c, b

        self._vertices = (a, b, c)
        self._edges = ((a, b), (b, c), (c, a))

    def _cross(self, a, b, p):
        ax, ay = a
        bx, by = b
        px, py = p
        return (bx - ax) * (py - ay) - (by - ay) * (px - ax)

    def __abs__(self):
        if not self._double_area:
            return 0
        return self._double_area / 2

    def __bool__(self):
        return bool(self._double_area)

    def __lt__(self, other):
        return self._double_area < other._double_area

    def __contains__(self, other):
        if not other:
            return True
        if not self:
            return False

        return all(
            self._cross(a, b, p) >= 0
            for a, b in self._edges
            for p in other._vertices
        )

    def __and__(self, other):
        if not self or not other:
            return False

        for triangle, opposite in ((self, other), (other, self)):
            for a, b in triangle._edges:
                if all(self._cross(a, b, p) < 0 for p in opposite._vertices):
                    return False
        return True


import sys
exec(sys.stdin.read())
