"""Day 31: Floyd-Warshall all-pairs shortest paths.

Computes shortest distances between every pair of vertices in a weighted
graph (negative edges allowed, but no negative cycles) by trying each
vertex as an intermediate stop.
"""

INF = float("inf")


def floyd_warshall(n, edges):
    """Return an n x n matrix of shortest distances.

    edges is an iterable of (u, v, w) directed edges.
    dist[i][j] is INF when j is unreachable from i.
    """
    dist = [[INF] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, w in edges:
        if w < dist[u][v]:
            dist[u][v] = w

    for k in range(n):
        dk = dist[k]
        for i in range(n):
            via_k = dist[i][k]
            if via_k == INF:
                continue
            di = dist[i]
            for j in range(n):
                if via_k + dk[j] < di[j]:
                    di[j] = via_k + dk[j]
    return dist


def _self_test():
    # Classic textbook graph (directed, one negative edge).
    edges = [
        (0, 1, 3), (0, 2, 8), (0, 4, -4),
        (1, 3, 1), (1, 4, 7),
        (2, 1, 4),
        (3, 0, 2), (3, 2, -5),
        (4, 3, 6),
    ]
    dist = floyd_warshall(5, edges)
    assert dist[0] == [0, 1, -3, 2, -4]
    assert dist[1] == [3, 0, -4, 1, -1]
    assert dist[3] == [2, -1, -5, 0, -2]

    # Unreachable pairs stay INF; diagonal stays 0.
    dist = floyd_warshall(3, [(0, 1, 5)])
    assert dist[0][1] == 5
    assert dist[1][0] == INF
    assert dist[2][2] == 0

    # A two-hop path beats a direct edge.
    dist = floyd_warshall(3, [(0, 2, 10), (0, 1, 3), (1, 2, 4)])
    assert dist[0][2] == 7

    print("All self-tests passed.")


if __name__ == "__main__":
    _self_test()
