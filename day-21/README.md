# Day 21: First Unique Character

Return the index of the first character that appears exactly once in
a string, or `-1` if there is none.

## Approach

- First pass: count every character with a dict.
- Second pass: scan again and return the first index whose count
  is one.
- O(n) time, O(k) space for k distinct characters.

## Run

```bash
python3 day-21/first_unique_character.py
```

The script runs its `assert` self-tests and prints
`All tests passed.` on success.
