A = [list(map(int, input().strip().split(",")))]
N = len(A[0])

for _ in range(N-1):
    row = [int(x) for x in input().strip().split(',')]
    A.append(row)
B = []
for _ in range(N):
    row = [int(x) for x in input().strip().split(',')]
    B.append(row)

C = [[0] * N for i in range(N)]

for i in range(N):
    for j in range(N):
        for k in range(N):
            C[i][j] += A[i][k]*B[k][j]

for row in C:
    print(",".join(map(str, row)))