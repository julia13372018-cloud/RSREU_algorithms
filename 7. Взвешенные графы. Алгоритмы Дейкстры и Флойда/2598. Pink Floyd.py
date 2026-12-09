import sys

def tokens():
    for line in sys.stdin.buffer:
        for tok in line.split():
            yield int(tok)

def solve():
    it = tokens()
    n = next(it, None)
    if n is None:
        return
    m = next(it)
    k = next(it)

    INF = 10**18
    dist = [[-INF] * n for _ in range(n)]
    nxt = [[-1] * n for _ in range(n)]
    edge_id = [[-1] * n for _ in range(n)]

    for i in range(n):
        dist[i][i] = 0

    for idx in range(1, m + 1):
        u = next(it) - 1
        v = next(it) - 1
        w = next(it)
        if w > dist[u][v]:
            dist[u][v] = w
            nxt[u][v] = v
            edge_id[u][v] = idx

    concerts = [next(it) - 1 for _ in range(k)]

    for mid in range(n):
        dist_mid = dist[mid]
        nxt_mid = nxt[mid]
        for i in range(n):
            d_im = dist[i][mid]
            if d_im == -INF:
                continue
            dist_i = dist[i]
            nxt_i = nxt[i]
            first_step = nxt_i[mid]
            for j in range(n):
                d_mj = dist_mid[j]
                if d_mj != -INF:
                    nd = d_im + d_mj
                    if nd > dist_i[j]:
                        dist_i[j] = nd
                        nxt_i[j] = first_step

    pos_cycles = [mid for mid in range(n) if dist[mid][mid] > 0]

    for idx in range(k - 1):
        u = concerts[idx]
        v = concerts[idx + 1]
        for mid in pos_cycles:
            if dist[u][mid] > -INF and dist[mid][v] > -INF:
                print("infinitely kind")
                return

    flights = []
    for idx in range(k - 1):
        curr = concerts[idx]
        target = concerts[idx + 1]
        while curr != target:
            nx = nxt[curr][target]
            flights.append(str(edge_id[curr][nx]))
            curr = nx

    sys.stdout.write(f"{len(flights)}\n")
    sys.stdout.write(" ".join(flights) + "\n")

if __name__ == "__main__":
    solve()
