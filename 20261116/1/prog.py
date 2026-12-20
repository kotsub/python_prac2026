from collections import UserString

class DivStr(UserString):
    def __init__(self, seq=""):
        super().__init__(seq)

    def __floordiv__(self, other):
        r = len(self) // other
        return (self[i * r:(i+1)*r] for i in range(other))

    def __mod__(self, args):
        r = len(self) // args
        return self[args*r:]


import sys
exec(sys.stdin.read())