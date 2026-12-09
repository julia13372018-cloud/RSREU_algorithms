import sys

class Node:
    def __init__(self, k):
        self.k = k
        self.l = None
        self.r = None

class derevo:
    def __init__(self):
        self.root = None

    def add(self, k):
        self.root = self._add(self.root, k)

    def _add(self, node, k):
        if node is None:
            return Node(k)
        if k < node.k:
            node.l = self._add(node.l, k)
        elif k > node.k:
            node.r = self._add(node.r, k)
        return node

    def n(self, k):
        return self._n(self.root, k, -1)

    def _n(self, node, k, node1):
        if node is None:
            return node1
        if node.k >= k:
            return self._n(node.l, k, node.k)
        else:
            return self._n(node.r, k, node1)

if __name__ == "__main__":
    lines = sys.stdin.buffer.read().splitlines()
    if lines:
        tree = derevo()
        n = int(lines[0])
        flag = False
        y = 0
        out = []

        for x in range(1, n + 1):
            a = lines[x].split()
            a1 = int(a[1])
            if a[0] == b'+':
                if flag:
                    a1 = (a1 + y) % 10**9
                tree.add(a1)
                flag = False
            elif a[0] == b'?':
                y = tree.n(a1)
                out.append(str(y))
                flag = True
        sys.stdout.write("\n".join(out) + ("\n" if out else ""))
