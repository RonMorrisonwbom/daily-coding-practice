# Day 30: Bellman-Ford Shortest Paths

Shortest paths from one source in a directed graph that may have
negative edge weights — the case Day 26's Dijkstra cannot handle.

## Approach

- Start with distance 0 at the source and infinity elsewhere.
- Relax every edge V-1 times. After k rounds, distances are correct
  for paths using at most k edges, and a shortest simple path never
  needs more than V-1 edges.
- Stop early if a full round changes nothing.
- Run one extra round: if any edge can still relax, a negative-weight
  cycle is reachable from the source and no shortest path exists.

Complexity: O(V * E).

## Run

```bash
python3 bellman_ford.py
```
