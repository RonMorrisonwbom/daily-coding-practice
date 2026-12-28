# Day 28: Kruskal's Minimum Spanning Tree

Find the cheapest set of edges that connects every vertex of a weighted
undirected graph, using the union-find from Day 27 to reject cycle edges.

## Approach

- Sort all edges by weight, cheapest first.
- Walk the sorted edges, adding an edge to the tree only when its two
  endpoints are in different union-find components.
- Stop once the tree holds `n - 1` edges; a disconnected graph yields a
  minimum spanning forest instead.

Complexity: O(E log E), dominated by the edge sort.

## Run

```bash
python3 kruskal_mst.py
```
