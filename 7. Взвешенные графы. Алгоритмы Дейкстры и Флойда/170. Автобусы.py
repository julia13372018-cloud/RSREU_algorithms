import sys

it = iter(sys.stdin.read().split())
n_str = next(it, None)
if n_str:
    N = int(n_str)
    d, v, R = int(next(it)), int(next(it)), int(next(it))
    graph = [[] for _ in range(N + 1)]
    for _ in range(R):
        u, t1, w, t2 = int(next(it)), int(next(it)), int(next(it)), int(next(it))
        graph[u].append((w, t1, t2))

    INF = float('inf')
    dist = [INF] * (N + 1)
    visited = [False] * (N + 1)
    dist[d] = 0
    for _ in range(N):
        min_t = INF
        curr = -1
        for i in range(1, N + 1):
            if not visited[i] and dist[i] < min_t:
                min_t = dist[i]
                curr = i
        if curr == -1:
            break
        visited[curr] = True
        for nxt_v, t1, t2 in graph[curr]:
            if dist[curr] <= t1 and t2 < dist[nxt_v]:
                dist[nxt_v] = t2
    print(dist[v] if dist[v] != INF else -1)
