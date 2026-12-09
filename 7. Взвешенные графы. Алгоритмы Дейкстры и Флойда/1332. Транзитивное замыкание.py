import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N = int(n_str)
    reach = [[int(next(it)) for _ in range(N)] for _ in range(N)]
    for k in range(N):
        for i in range(N):
            for j in range(N):
                if reach[i][k] == 1 and reach[k][j] == 1:
                    reach[i][j] = 1
    for row in reach:
        print(*row)
