# Day 33: Knuth-Morris-Pratt String Matching

Find every occurrence of a pattern in a text in linear time, never backing up in the text.

## Approach

The prefix function records, for each pattern prefix, the longest proper prefix that is also a suffix. On a mismatch the scan falls back to that length instead of restarting, so each text character is processed once. Overlapping matches are kept.

Complexity: O(n + m) time, O(m) space.

## Run

```bash
python3 day-33/kmp_search.py
```

The script runs its assert-based self-tests and prints
`All self-tests passed.` when they succeed.
