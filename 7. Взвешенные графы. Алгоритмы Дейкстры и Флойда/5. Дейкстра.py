import sys

data = sys.stdin.read().split()
if data:
    N, S, F = int(data[0]), int(data[1]) - 1, int(data[2]) - 1
    graph = []
    idx = 3
    for _ in range(N):
        graph.append([int(x) for x in data[idx:idx + N]])
        idx += N

    INF = float('inf')
    visited = [False] * N
    dist = [INF] * N
    dist[S] = 0

    for _ in range(N):
        min_dist = INF
        min_index = -1
        for i in range(N):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_index = i
        if min_index == -1:
            break
        visited[min_index] = True
        for i in range(N):
            if graph[min_index][i] >= 0:
                new_dist = dist[min_index] + graph[min_index][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist

    print(dist[F] if dist[F] != INF else -1)
