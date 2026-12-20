def walk2d():
    x, y = 0, 0
    stepx, stepy = 0, 0
    while True:
        step = yield (x, y)
        if step is not None:
            stepx, stepy = step
        x += stepx
        y += stepy



it = walk2d()
print(next(it))
print(it.send((1, 2)))
print(next(it))
print(it.send((-1, 0)))
print(next(it))
print(it.send(None))
print(next(it))