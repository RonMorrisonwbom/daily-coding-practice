# Day 27: Union-Find

A disjoint-set data structure that tracks which elements belong to the
same connected component, supporting `find`, `union`, and `connected`
queries in near-constant amortized time.

## Approach

- Each element starts as its own set (`parent[i] = i`).
- `find(x)` walks up parent pointers to the set representative and
  compresses the path so future lookups are faster.
- `union(a, b)` merges two sets by attaching the lower-rank root under
  the higher-rank one (union by rank), keeping trees shallow.
- A component counter tracks how many separate sets remain.

Amortized complexity per operation: O(α(n)), effectively constant.

## Run

```bash
python3 union_find.py
```
