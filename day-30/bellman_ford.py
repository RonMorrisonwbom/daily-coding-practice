"""Day 30: Bellman-Ford shortest paths.

Unlike Day 26's Dijkstra, Bellman-Ford allows negative edge weights.
Relax every edge V-1 times: after k rounds, distances are correct for
paths using at most k edges, and a shortest simple path uses at most
V-1 edges. One extra round that still improves a distance proves a
negative-weight cycle is reachable from the source.
"""

INF = float("inf")


def bellman_ford(num_vertices, edges, source):
    """Return shortest distances from source, or None on a negative cycle.

    edges is a list of (u, v, weight) directed edges.
    Unreachable vertices keep distance INF.
    """
    dist = [INF] * num_vertices
    dist[source] = 0

    for _ in range(num_vertices - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break

    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            return None  # reachable negative-weight cycle
    return dist


if __name__ == "__main__":
    # Classic textbook graph with negative edges but no negative cycle.
    edges = [
        (0, 1, 6), (0, 3, 7),
        (1, 2, 5), (1, 3, 8), (1, 4, -4),
        (2, 1, -2),
        (3, 2, -3), (3, 4, 9),
        (4, 0, 2), (4, 2, 7),
    ]
    result = bellman_ford(5, edges, 0)
    print(result)
    assert result == [0, 2, 4, 7, -2]

    # Negative cycle 1 -> 2 -> 1 totals -1, reachable from 0.
    assert bellman_ford(3, [(0, 1, 1), (1, 2, -2), (2, 1, 1)], 0) is None

    # Unreachable vertices stay at INF; single vertex needs no rounds.
    assert bellman_ford(3, [(0, 1, 3)], 0) == [0, 3, INF]
    assert bellman_ford(1, [], 0) == [0]

    print("All self-tests passed.")
