
class Maze:
    def __init__(self, n):
        size = 2 * n + 1
        self._grid = [["█"] * size for _ in range(size)]

        for y in range(1, size, 2):
            for x in range(1, size, 2):
                self._grid[y][x] = "·"

    def _coordinates(self, key):
        x0, middle, y1 = key
        y0, x1 = middle.start, middle.stop
        return 2 * x0 + 1, 2 * y0 + 1, 2 * x1 + 1, 2 * y1 + 1

    def __setitem__(self, key, value):
        x0, y0, x1, y1 = self._coordinates(key)

        if x0 == x1:
            low, high = sorted((y0, y1))
            for y in range(low + 1, high, 2):
                self._grid[y][x0] = value
        elif y0 == y1:
            low, high = sorted((x0, x1))
            for x in range(low + 1, high, 2):
                self._grid[y0][x] = value

    def __getitem__(self, key):
        x0, y0, x1, y1 = self._coordinates(key)
        stack = [(x0, y0)]
        visited = {(x0, y0)}

        while stack:
            x, y = stack.pop()
            if (x, y) == (x1, y1):
                return True

            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if self._grid[y + dy][x + dx] == "·":
                    neighbor = (x + 2 * dx, y + 2 * dy)
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

        return False

    def __str__(self):
        return "\n".join("".join(row) for row in self._grid)


import sys
exec(sys.stdin.read())
