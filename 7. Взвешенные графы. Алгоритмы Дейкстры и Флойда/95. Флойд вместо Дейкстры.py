import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N = int(n_str)
    s, t = int(next(it)) - 1, int(next(it)) - 1
    INF = float('inf')
    dist = [[INF] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            w = int(next(it))
            if w != -1:
                dist[i][j] = w
        dist[i][i] = 0

    for k in range(N):
        for i in range(N):
            for j in range(N):
                if dist[i][k] != INF and dist[k][j] != INF:
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    print(dist[s][t] if dist[s][t] != INF else -1)
