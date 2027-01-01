"""Day 32: Prim's minimum spanning tree, growing one tree from a start vertex."""

import heapq


def prim_mst(n, edges, start=0):
    """Return (total_weight, chosen_edges) for the minimum spanning tree.

    edges is a list of (weight, u, v) over vertices 0..n-1. A min-heap holds
    every edge crossing from the tree to an unvisited vertex; the cheapest
    such edge is always safe to take. A disconnected graph yields only the
    tree over the start vertex's component.
    """
    adjacency = [[] for _ in range(n)]
    for weight, u, v in edges:
        adjacency[u].append((weight, u, v))
        adjacency[v].append((weight, v, u))

    visited = [False] * n
    visited[start] = True
    heap = list(adjacency[start])
    heapq.heapify(heap)

    total = 0
    chosen = []
    while heap and len(chosen) < n - 1:
        weight, u, v = heapq.heappop(heap)
        if visited[v]:
            continue
        visited[v] = True
        total += weight
        chosen.append((weight, u, v))
        for edge in adjacency[v]:
            if not visited[edge[2]]:
                heapq.heappush(heap, edge)
    return total, chosen


def _self_test():
    # Same textbook graph as Day 28: Prim must reach the same MST weight.
    edges = [
        (4, 0, 1), (8, 0, 7), (8, 1, 2), (11, 1, 7), (7, 2, 3),
        (4, 2, 5), (2, 2, 8), (9, 3, 4), (14, 3, 5), (10, 4, 5),
        (2, 5, 6), (1, 6, 7), (6, 6, 8), (7, 7, 8),
    ]
    total, chosen = prim_mst(9, edges)
    assert total == 37
    assert len(chosen) == 8
    # Every vertex is reached exactly once as a new endpoint.
    assert sorted(v for _, _, v in chosen) == list(range(1, 9))

    # Triangle: the expensive edge that would close the cycle is skipped.
    total, chosen = prim_mst(3, [(1, 0, 1), (2, 1, 2), (10, 0, 2)])
    assert total == 3
    assert len(chosen) == 2

    # Disconnected graph: only the start vertex's component is spanned.
    total, chosen = prim_mst(4, [(5, 0, 1), (7, 2, 3)])
    assert total == 5
    assert chosen == [(5, 0, 1)]

    # Single vertex needs no edges.
    assert prim_mst(1, []) == (0, [])
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
