"""Day 26: Dijkstra's shortest path on a weighted graph."""

import heapq
import math


def dijkstra(graph, start):
    """Return shortest distances from start to every node.

    graph: dict node -> list of (neighbor, weight) with weight >= 0.
    Unreachable nodes get math.inf.
    """
    dist = {node: math.inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, math.inf):
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


def _self_test():
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
        "E": [],  # isolated
    }
    dist = dijkstra(graph, "A")
    assert dist["A"] == 0
    assert dist["B"] == 1
    assert dist["C"] == 3  # A->B->C beats direct A->C (4)
    assert dist["D"] == 4  # A->B->C->D
    assert dist["E"] == math.inf
    print(dist)
    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
