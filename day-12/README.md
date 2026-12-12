# Day 12: two sum

Find two indices in a list whose values add up to a target.

## Approach

One pass with a hash map: for each value, check whether its complement
(`target - value`) was already seen. If so, return the stored index and
the current index; otherwise store the current value and its index.
This is O(n) time and O(n) extra space, instead of checking every pair.

## Run

```bash
python3 day-12/two_sum.py
```
