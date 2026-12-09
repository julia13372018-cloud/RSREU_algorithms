import sys

class Node:
    def __init__(self, k):
        self.k = k
        self.l = None
        self.r = None

class derevo:
    def __init__(self):
        self.root = None
        self.flag = "YES"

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

    def obvd(self):
        self._obvd(self.root)

    def _obvd(self, node):
        if node is None:
            return 0
        lh = self._obvd(node.l)
        rh = self._obvd(node.r)
        if abs(lh - rh) > 1:
            self.flag = "NO"
        return max(lh, rh) + 1

if __name__ == "__main__":
    tree = derevo()
    nums = [int(x) for x in sys.stdin.read().split()]
    for x in nums:
        if x == 0:
            break
        tree.add(x)
    tree.obvd()
    print(tree.flag)
