"""Day 21: First unique character.

Return the index of the first character that appears exactly once in
a string, or -1 if there is none. Two passes: count every character
with a dict, then scan again for the first count of one. O(n) time,
O(k) space for k distinct characters.
"""


def first_unique_index(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(text):
        if counts[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    assert first_unique_index("leetcode") == 0
    assert first_unique_index("loveleetcode") == 2
    assert first_unique_index("aabb") == -1
    assert first_unique_index("") == -1
    assert first_unique_index("z") == 0
    print("All tests passed.")
