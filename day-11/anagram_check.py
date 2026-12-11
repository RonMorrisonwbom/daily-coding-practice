"""Day 11: anagram check.

判断两个字符串是否为变位词（anagram）：忽略大小写、空格和标点，
只比较字母出现的次数是否相同。
"""


from collections import Counter


def _letters(text: str) -> Counter:
    """Return a Counter of the letters in text, lower-cased."""
    return Counter(char for char in text.lower() if char.isalpha())


def is_anagram(first: str, second: str) -> bool:
    """Return True when the two strings use exactly the same letters."""
    return _letters(first) == _letters(second)


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Group words that are anagrams of each other, keeping input order."""
    groups: dict[tuple, list[str]] = {}
    for word in words:
        key = tuple(sorted(_letters(word).items()))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def main() -> None:
    for pair in [("listen", "silent"), ("hello", "world"), ("Dormitory", "dirty room")]:
        print(f"{pair[0]!r} vs {pair[1]!r}: {is_anagram(*pair)}")
    print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))


if __name__ == "__main__":
    main()


# Self-tests
assert is_anagram("listen", "silent")
assert is_anagram("Dormitory", "dirty room")
assert is_anagram("Astronomer", "Moon starer")
assert is_anagram("", "")
assert not is_anagram("hello", "world")
assert not is_anagram("apple", "apples")
assert not is_anagram("rat", "car")
assert group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) == [
    ["eat", "tea", "ate"],
    ["tan", "nat"],
    ["bat"],
]
assert group_anagrams([]) == []
assert group_anagrams(["abc"]) == [["abc"]]
print("All self-tests passed.")
