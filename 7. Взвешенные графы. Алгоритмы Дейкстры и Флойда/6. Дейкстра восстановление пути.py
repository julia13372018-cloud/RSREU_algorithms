import sys

data = sys.stdin.read().split()
if data:
    n, start, end = int(data[0]), int(data[1]) - 1, int(data[2]) - 1
    graph = []
    idx = 3
    for _ in range(n):
        graph.append([int(x) for x in data[idx:idx + n]])
        idx += n

    visited = [False] * n
    dist = [float('inf')] * n
    dist[start] = 0
    prev = [-1] * n

    for _ in range(n):
        min_dist = float('inf')
        min_index = -1
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                min_index = i
        if min_index == -1:
            break
        visited[min_index] = True
        for i in range(n):
            if graph[min_index][i] >= 0:
                new_dist = dist[min_index] + graph[min_index][i]
                if new_dist < dist[i]:
                    dist[i] = new_dist
                    prev[i] = min_index

    if dist[end] == float('inf'):
        print(-1)
    else:
        curr = end
        ans = [curr + 1]
        while prev[curr] != -1:
            curr = prev[curr]
            ans.append(curr + 1)
        print(*ans[::-1])
