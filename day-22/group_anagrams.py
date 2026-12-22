"""Day 22: Group anagrams.

Group words that are anagrams of each other. Two words are anagrams
when they contain the same letters with the same counts, so the
sorted letters of a word make a perfect dictionary key.
"""


def group_anagrams(words):
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted(sorted(group) for group in result)
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([]) == []
    assert group_anagrams(["a"]) == [["a"]]
    assert group_anagrams(["ab", "ba", "abc"]) == [["ab", "ba"], ["abc"]]
    print("All tests passed.")
