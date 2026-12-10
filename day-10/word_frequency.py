"""Day 10: word frequency counter.

Count how often each word appears in a text, using a dictionary.
Words are lower-cased and stripped of surrounding punctuation so
that "Hello," and "hello" count as the same word.
"""


import re


def word_frequency(text: str) -> dict[str, int]:
    """Return a dict mapping each word to its number of occurrences."""
    words = re.findall(r"[a-z0-9']+", text.lower())
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent words, most frequent first."""
    counts = word_frequency(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    sample = "Hello world, hello Muse. Hello world!"
    print("counts:", word_frequency(sample))
    print("most common:", most_common(sample, 2))


if __name__ == "__main__":
    main()


# Self-tests
assert word_frequency("") == {}
assert word_frequency("Hello hello HELLO") == {"hello": 3}
assert word_frequency("one two one") == {"one": 2, "two": 1}
assert word_frequency("Hello, world! Hello world.") == {"hello": 2, "world": 2}
assert most_common("a b a c a b", 2) == [("a", 3), ("b", 2)]
assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
print("All self-tests passed.")
