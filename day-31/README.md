# Day 31: Floyd-Warshall All-Pairs Shortest Paths

Computes the shortest distance between every pair of vertices in a weighted
directed graph. Negative edges are allowed (no negative cycles).

## Approach

Start with a distance matrix holding direct edge weights (0 on the diagonal,
infinity elsewhere). Then, for each vertex `k` in turn, allow paths that pass
through `k` as an intermediate stop: if `dist[i][k] + dist[k][j]` is shorter
than `dist[i][j]`, update it. After every vertex has been tried as the
intermediate stop, the matrix holds all-pairs shortest distances.

Time complexity is O(n^3); space complexity is O(n^2).

## Run

```bash
python3 day-31/floyd_warshall.py
```

The script runs its assert-based self-tests and prints
`All self-tests passed.` when they succeed.
