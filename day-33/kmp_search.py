"""Day 33: Knuth-Morris-Pratt string matching."""


def prefix_function(pattern):
    """pi[i] = length of the longest proper prefix of pattern[:i+1]
    that is also a suffix of it."""
    pi = [0] * len(pattern)
    k = 0
    for i in range(1, len(pattern)):
        while k > 0 and pattern[i] != pattern[k]:
            k = pi[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        pi[i] = k
    return pi


def kmp_search(text, pattern):
    """Return all start indices where pattern occurs in text (overlaps kept)."""
    if not pattern:
        return list(range(len(text) + 1))
    pi = prefix_function(pattern)
    matches, k = [], 0
    for i, ch in enumerate(text):
        while k > 0 and ch != pattern[k]:
            k = pi[k - 1]
        if ch == pattern[k]:
            k += 1
        if k == len(pattern):
            matches.append(i - len(pattern) + 1)
            k = pi[k - 1]
    return matches


if __name__ == "__main__":
    assert prefix_function("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aa") == [0, 1, 2, 3]  # overlaps
    assert kmp_search("hello", "xyz") == []
    assert kmp_search("", "a") == []
    assert kmp_search("abc", "") == [0, 1, 2, 3]
    print("All self-tests passed.")
