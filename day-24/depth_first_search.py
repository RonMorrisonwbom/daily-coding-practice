"""Day 24: depth-first search on an unweighted graph."""


def dfs(graph, start):
    """Return nodes in DFS preorder starting from start, visiting each once."""
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return order


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": [], "E": []}
    assert dfs(graph, "A") == ["A", "B", "D", "C", "E"]
    assert dfs(graph, "C") == ["C", "D", "E"]
    assert dfs({}, "X") == ["X"]
    cyclic = {"A": ["B"], "B": ["A", "C"], "C": ["B"]}
    assert dfs(cyclic, "A") == ["A", "B", "C"]
    print("All tests passed.")
