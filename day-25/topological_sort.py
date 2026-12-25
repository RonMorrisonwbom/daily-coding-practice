"""Day 25: Topological sort (Kahn's algorithm).

Given a directed acyclic graph as an adjacency dict, return an ordering
of the nodes such that every edge u -> v places u before v.
Returns an empty list if the graph contains a cycle.
"""

from collections import deque


def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for neighbours in graph.values():
        for neighbour in neighbours:
            indegree.setdefault(neighbour, 0)
            indegree[neighbour] += 1

    queue = deque(sorted(node for node, degree in indegree.items() if degree == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == len(indegree) else []


if __name__ == "__main__":
    courses = {
        "math": ["physics", "cs"],
        "physics": ["cs"],
        "cs": ["ai"],
        "ai": [],
        "english": [],
    }
    result = topological_sort(courses)
    print(result)

    position = {node: i for i, node in enumerate(result)}
    assert position["math"] < position["physics"] < position["cs"] < position["ai"]
    assert set(result) == set(courses)
    assert topological_sort({"a": ["b"], "b": ["a"]}) == []
    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    print("All self-tests passed.")
