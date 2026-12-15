"""Day 15: longest substring without repeating characters.

Find the length of the longest substring with no repeated character
(sliding window).
"""


def longest_substring(s):
    """Return the length of the longest substring without repeats."""
    last_seen = {}
    start = 0
    best = 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            # Move the window past the previous occurrence.
            start = last_seen[ch] + 1
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    print(longest_substring("abcabcbb"))
    print(longest_substring("bbbbb"))
    print(longest_substring("pwwkew"))

    assert longest_substring("abcabcbb") == 3
    assert longest_substring("bbbbb") == 1
    assert longest_substring("pwwkew") == 3
    assert longest_substring("") == 0
    assert longest_substring("abcdef") == 6
    assert longest_substring("abba") == 2
    print("All self-tests passed.")
