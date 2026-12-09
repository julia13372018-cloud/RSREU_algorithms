import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N, E, M = int(n_str), int(next(it)), int(next(it))
    graph = [[] for _ in range(N + 1)]
    for _ in range(M):
        K = int(next(it))
        stops = [(int(next(it)), int(next(it))) for _ in range(K)]
        for i in range(K):
            for j in range(i + 1, K):
                graph[stops[i][0]].append((stops[j][0], stops[i][1], stops[j][1]))

    INF = float('inf')
    dist = [INF] * (N + 1)
    visited = [False] * (N + 1)
    dist[1] = 0
    for _ in range(N):
        min_t = INF
        u = -1
        for i in range(1, N + 1):
            if not visited[i] and dist[i] < min_t:
                min_t = dist[i]
                u = i
        if u == -1:
            break
        visited[u] = True
        for v, t1, t2 in graph[u]:
            if dist[u] <= t1 and t2 < dist[v]:
                dist[v] = t2
    print(dist[E] if dist[E] != INF else -1)
