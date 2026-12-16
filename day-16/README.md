# Day 16: rotate array

Rotate a list to the right by `k` steps, in place.

## Approach

Three reversals do the job with O(1) extra space: reverse the whole
list, then reverse the first `k` elements, then reverse the rest.
`k` is first reduced modulo the length, so rotating by more than the
length (or by a multiple of it) behaves sensibly. This is O(n) time.

## Run

```bash
python3 day-16/rotate_array.py
```
