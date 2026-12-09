import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N = int(n_str)
    dist = [[int(next(it)) for _ in range(N)] for _ in range(N)]
    for k in range(N):
        for i in range(N):
            for j in range(N):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    neg_cycle = any(dist[i][i] < 0 for i in range(N))
    if neg_cycle:
        print(-1)
    else:
        ans = float('inf')
        for i in range(N):
            for j in range(N):
                if i != j:
                    ans = min(ans, dist[i][j])
        print(ans)
