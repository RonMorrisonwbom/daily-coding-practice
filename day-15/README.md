# Day 15: longest substring without repeating characters

Find the length of the longest substring with no repeated character.

## Approach

A sliding window scans the string once, remembering the last index
where each character appeared. When a character repeats inside the
current window, the window's left edge jumps just past its previous
occurrence; otherwise the window keeps growing. The answer is the
widest the window ever gets. This is O(n) time and O(min(n, alphabet))
extra space.

## Run

```bash
python3 day-15/longest_substring.py
```
