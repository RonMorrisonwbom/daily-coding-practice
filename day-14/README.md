# Day 14: maximum subarray

Find the largest sum of any contiguous subarray.

## Approach

Kadane's algorithm scans the list once, keeping the best sum of a
subarray ending at the current position: either extend the previous
subarray or start a new one at this element, whichever is larger.
The overall answer is the largest of those running values. This is
O(n) time and O(1) extra space.

## Run

```bash
python3 day-14/max_subarray.py
```
