# Day 26: Dijkstra's Shortest Path

Find the shortest distances from a start node to every other node in a
weighted graph with non-negative edge weights, using a min-heap
(priority queue).

## Approach

- Keep a distance table, initially infinity except the start node at 0.
- Repeatedly pop the node with the smallest tentative distance; if the
  popped value is stale (larger than the recorded distance), skip it.
- Relax each outgoing edge: if going through the current node is
  shorter, update the neighbor's distance and push it onto the heap.
- Unreachable nodes keep distance `math.inf`.

Time complexity: O((V + E) log V).

## Run

```bash
python3 dijkstra.py
```
