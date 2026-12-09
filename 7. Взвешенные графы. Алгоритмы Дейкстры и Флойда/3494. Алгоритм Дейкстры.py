import sys
import heapq
from array import array

def tokens():
    for line in sys.stdin.buffer:
        for tok in line.split():
            yield int(tok)

def solve():
    it = tokens()
    num = next(it, None)
    if num is None:
        return
    INF = 2009000999
    write = sys.stdout.write
    heappop = heapq.heappop
    heappush = heapq.heappush

    for _ in range(num):
        n = next(it)
        m = next(it)
        head = array('i', [-1]) * n
        to = array('i', [0]) * (2 * m)
        weight = array('i', [0]) * (2 * m)
        nxt = array('i', [0]) * (2 * m)
        idx = 0
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)
            to[idx] = v
            weight[idx] = w
            nxt[idx] = head[u]
            head[u] = idx
            idx += 1
            to[idx] = u
            weight[idx] = w
            nxt[idx] = head[v]
            head[v] = idx
            idx += 1

        start = next(it)
        dist = [INF] * n
        dist[start] = 0
        pq = [(0, start)]

        while pq:
            d, u = heappop(pq)
            if d > dist[u]:
                continue
            e = head[u]
            while e != -1:
                v = to[e]
                nd = d + weight[e]
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(pq, (nd, v))
                e = nxt[e]

        write(" ".join(map(str, dist)) + "\n")

if __name__ == "__main__":
    solve()
