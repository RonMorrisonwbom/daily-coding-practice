# Day 22: Group Anagrams

Group words that are anagrams of each other.

## Approach

- Use each word's sorted letters as a dictionary key: anagrams
  share the same key, non-anagrams do not.
- Append each word to the list for its key, then return the lists.
- O(n * k log k) time for n words of length up to k, O(n * k) space.

## Run

```bash
python3 day-22/group_anagrams.py
```

The script runs its `assert` self-tests and prints
`All tests passed.` on success.
