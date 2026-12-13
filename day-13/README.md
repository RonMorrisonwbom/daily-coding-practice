# Day 13: merge intervals

Merge all overlapping intervals into a list of disjoint intervals.

## Approach

Sort the intervals by their start. Walk through them once, keeping the
last merged interval: if the next interval starts before (or at) the
last one's end, extend the end to the larger of the two; otherwise
start a new merged interval. Sorting dominates the cost, so this is
O(n log n) time and O(n) space for the result.

## Run

```bash
python3 day-13/merge_intervals.py
```
