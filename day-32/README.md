# Day 32: Prim's Minimum Spanning Tree

Find the cheapest set of edges that connects every vertex of a weighted
undirected graph, growing a single tree outward from a start vertex
instead of merging components like Day 28's Kruskal. (Prepared for
Day 29, which was missed; relabeled, not backdated.)

## Approach

- Keep a min-heap of every edge crossing from the tree to an unvisited
  vertex.
- Repeatedly take the cheapest crossing edge; it is always safe, since
  any spanning tree must cross that cut with an edge at least as heavy.
- Mark the new vertex visited and push its edges to unvisited neighbours.
- A disconnected graph yields only the tree over the start component.

Complexity: O(E log E) with a binary heap.

## Run

```bash
python3 day-32/prim_mst.py
```

The script runs its assert-based self-tests and prints
`All self-tests passed.` when they succeed.
