"""Day 27: Union-Find (disjoint set) with path compression and union by rank."""


class UnionFind:
    """Track connected components over elements 0..n-1."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        """Return the representative of x's set, compressing the path."""
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge the sets containing a and b. Return True if merged."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def _self_test():
    uf = UnionFind(6)
    assert uf.components == 6
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.union(3, 4)
    assert not uf.union(0, 2)  # already connected
    assert uf.connected(0, 2)
    assert not uf.connected(2, 3)
    assert uf.components == 3  # {0,1,2}, {3,4}, {5}
    assert uf.union(2, 5)
    assert uf.connected(0, 5)
    assert uf.components == 2
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
