"""Day 12: two sum.

Find two indices whose values add up to a target, in one pass
using a hash map of values already seen.
"""


def two_sum(nums, target):
    """Return [i, j] with nums[i] + nums[j] == target, or None."""
    seen = {}
    for j, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], j]
        seen[value] = j
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
    print(two_sum([3, 3], 6))
    print(two_sum([1, 2, 3], 7))

    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None
    print("All self-tests passed.")
