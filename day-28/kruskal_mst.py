"""Day 28: Kruskal's minimum spanning tree, built on Day 27's union-find."""


class UnionFind:
    """Track connected components over elements 0..n-1."""

    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge two sets. Return True if they were separate."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        self.parent[rb] = ra
        return True


def kruskal_mst(n, edges):
    """Return (total_weight, chosen_edges) for the minimum spanning tree.

    edges is a list of (weight, u, v) over vertices 0..n-1. Edges are
    considered cheapest first; an edge joins the tree only when its
    endpoints are still in different components, so no cycle can form.
    A disconnected graph yields a minimum spanning forest.
    """
    uf = UnionFind(n)
    total = 0
    chosen = []
    for weight, u, v in sorted(edges):
        if uf.union(u, v):
            total += weight
            chosen.append((weight, u, v))
            if len(chosen) == n - 1:
                break
    return total, chosen


def _self_test():
    # Classic textbook graph: MST weight 37 over 9 vertices.
    edges = [
        (4, 0, 1), (8, 0, 7), (8, 1, 2), (11, 1, 7), (7, 2, 3),
        (4, 2, 5), (2, 2, 8), (9, 3, 4), (14, 3, 5), (10, 4, 5),
        (2, 5, 6), (1, 6, 7), (6, 6, 8), (7, 7, 8),
    ]
    total, chosen = kruskal_mst(9, edges)
    assert total == 37
    assert len(chosen) == 8
    assert chosen == sorted(chosen)

    # Triangle: the expensive edge that would close the cycle is skipped.
    total, chosen = kruskal_mst(3, [(1, 0, 1), (2, 1, 2), (10, 0, 2)])
    assert total == 3
    assert len(chosen) == 2

    # Disconnected graph: a spanning forest, one tree per component.
    total, chosen = kruskal_mst(4, [(5, 0, 1), (7, 2, 3)])
    assert total == 12
    assert len(chosen) == 2

    # Single vertex needs no edges.
    assert kruskal_mst(1, []) == (0, [])
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
