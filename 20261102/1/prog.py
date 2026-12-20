def fib(m, n):
    f_1 = 1
    f_2 = 1
    pos = 0
    
    while pos < m:
        f_1, f_2 = f_2, f_1 + f_2
        pos += 1

    for _ in range(n):
        yield f_1
        f_1, f_2 = f_2, f_1 + f_2


import sys
exec(sys.stdin.read())