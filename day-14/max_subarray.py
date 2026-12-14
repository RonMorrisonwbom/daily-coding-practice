"""Day 14: maximum subarray.

Find the largest sum of any contiguous subarray (Kadane's algorithm).
"""


def max_subarray(nums):
    """Return the maximum sum of a non-empty contiguous subarray."""
    if not nums:
        raise ValueError("nums must not be empty")
    best = current = nums[0]
    for value in nums[1:]:
        # Either extend the current subarray or start a new one here.
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print(max_subarray([1]))
    print(max_subarray([5, 4, -1, 7, 8]))

    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1
    assert max_subarray([2, -1, 2]) == 3
    print("All self-tests passed.")
