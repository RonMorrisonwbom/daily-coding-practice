# Day 25: Topological Sort

Orders the nodes of a directed acyclic graph so that every edge
`u -> v` places `u` before `v`, using Kahn's algorithm: repeatedly
emit a node with indegree zero and remove its outgoing edges.
If the emitted count falls short of the node count, the graph has
a cycle and an empty list is returned.

## Run

```bash
python3 day-25/topological_sort.py
```

The script prints a valid course ordering and runs assert-based
self-tests, including a cyclic graph that must return `[]`.
