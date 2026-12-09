import sys
import heapq

def solve():
    it = sys.stdin.buffer
    first_line = it.readline()
    if not first_line:
        return
    parts = first_line.split()
    n = int(parts[0])
    m = int(parts[1])

    if n == 1:
        print(10000000)
        return

    adj = [[] for _ in range(n + 1)]
    possible_cups = set()

    for line in it:
        if not line.strip():
            continue
        p = line.split()
        u = int(p[0])
        v = int(p[1])
        t = int(p[2])
        w = int(p[3])
        if w >= 3000000:
            adj[u].append((w, t, v))
            adj[v].append((w, t, u))
            c = (w - 3000000) // 100
            possible_cups.add(10000000 if c > 10000000 else c)

    if not possible_cups:
        print(0)
        return

    for u in range(1, n + 1):
        if adj[u]:
            adj[u].sort(reverse=True)

    cups_list = sorted(possible_cups)
    possible_cups.clear()

    INF = 10**18
    heappop = heapq.heappop
    heappush = heapq.heappush

    def can_deliver(cups):
        max_w = 3000000 + cups * 100
        dist = [INF] * (n + 1)
        dist[1] = 0
        pq = [(0, 1)]
        while pq:
            d, u = heappop(pq)
            if d > dist[u]:
                continue
            if u == n:
                return d <= 1440
            for w, t, v in adj[u]:
                if w < max_w:
                    break
                nd = d + t
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
        return dist[n] <= 1440

    left = 0
    right = len(cups_list) - 1
    ans = 0
    while left <= right:
        mid = (left + right) // 2
        if can_deliver(cups_list[mid]):
            ans = cups_list[mid]
            left = mid + 1
        else:
            right = mid - 1

    print(ans)

if __name__ == "__main__":
    solve()
