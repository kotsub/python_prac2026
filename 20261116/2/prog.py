from math import isfinite

class BadTriangle(Exception):
    pass


class InvalidInput(Exception):
    pass



def triangleSquare(inStr):
    try:
        (x1, y1), (x2, y2), (x3, y3) = eval(inStr)
    except:
        raise InvalidInput("Invalid input")

    crdnts = (x1, x2, x3, y1, y2, y3)
    if not all(isinstance(i, (int, float)) for i in crdnts):
        raise BadTriangle("Not a triangle")

    try:
        square = abs((x2-x1) * (y3-y1) - (x3-x1) * (y2-y1)) / 2

    except Exception:
        raise BadTriangle("Not a triangle")

    if square == 0 or not isfinite(square):
        raise BadTriangle("Not a triangle")

    return square



while True:
    inStr = input()
    try:
        ans = triangleSquare(inStr)
    except InvalidInput as e:
        print(e)
    except BadTriangle as e:
        print(e)
    else:
        print(f"{ans:.2f}")
        break
        