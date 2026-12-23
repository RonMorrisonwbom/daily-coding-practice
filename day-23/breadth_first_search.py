"""Day 23: breadth-first search on an unweighted graph."""

from collections import deque


def bfs(graph, start):
    """Return nodes in BFS order starting from start."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": [], "E": []}
    assert bfs(graph, "A") == ["A", "B", "C", "D", "E"]
    assert bfs(graph, "C") == ["C", "D", "E"]
    assert bfs({}, "X") == ["X"]
    print("All tests passed.")
