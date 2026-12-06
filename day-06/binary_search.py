"""Day 6: binary search.

在一个已排序的整数列表中用二分查找定位目标值，返回下标，未找到返回 -1。
"""


def binary_search(values: list[int], target: int) -> int:
    """Return the index of target in sorted values, or -1 if absent."""
    lo, hi = 0, len(values) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def main() -> None:
    data = [1, 3, 5, 7, 9, 11, 13]
    for target in [7, 1, 13, 4, 0, 20]:
        print(f"{target} in {data} -> {binary_search(data, target)}")


if __name__ == "__main__":
    main()


# Self-tests
assert binary_search([1, 3, 5, 7, 9], 7) == 3
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([], 1) == -1
assert binary_search([5], 5) == 0
assert binary_search([5], 3) == -1
print("All self-tests passed.")
