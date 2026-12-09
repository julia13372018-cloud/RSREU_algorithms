import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N = int(n_str)
    cost = [int(next(it)) for _ in range(N)]
    M = int(next(it))
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = int(next(it)) - 1, int(next(it)) - 1
        graph[u].append((v, cost[u]))
        graph[v].append((u, cost[v]))

    INF = float('inf')
    dist = [INF] * N
    visited = [False] * N
    dist[0] = 0
    for _ in range(N):
        min_d = INF
        u = -1
        for i in range(N):
            if not visited[i] and dist[i] < min_d:
                min_d = dist[i]
                u = i
        if u == -1:
            break
        visited[u] = True
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    print(dist[N - 1] if dist[N - 1] != INF else -1)
