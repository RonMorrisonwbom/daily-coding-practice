"""Day 5: bubble sort.

对一列整数做冒泡排序，返回排好序的新列表。
"""


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    result = list(values)
    n = len(result)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    for case in ([5, 2, 9, 1, 7], [3, 3, 1, 2], [], [42]):
        print(f"{case} -> {bubble_sort(case)}")


if __name__ == "__main__":
    main()


# Self-tests
assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
assert bubble_sort([]) == []
assert bubble_sort([42]) == [42]
assert bubble_sort([3, 2, 1]) == [1, 2, 3]
assert bubble_sort([1, 2, 3]) == [1, 2, 3]
print("All self-tests passed.")
