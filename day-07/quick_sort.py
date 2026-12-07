"""Day 7: quick sort.

用快速排序对一列整数排序，返回排好序的新列表。
"""


def quick_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    left = [v for v in values if v < pivot]
    middle = [v for v in values if v == pivot]
    right = [v for v in values if v > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def main() -> None:
    for case in ([5, 2, 9, 1, 7], [3, 3, 1, 2], [], [42]):
        print(f"{case} -> {quick_sort(case)}")


if __name__ == "__main__":
    main()


# Self-tests
assert quick_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert quick_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
assert quick_sort([]) == []
assert quick_sort([42]) == [42]
assert quick_sort([3, 2, 1]) == [1, 2, 3]
assert quick_sort([1, 2, 3]) == [1, 2, 3]
assert quick_sort([5, 5, 5]) == [5, 5, 5]
print("All self-tests passed.")
