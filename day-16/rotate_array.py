"""Day 16: rotate array.

Rotate a list to the right by k steps, in place, using three reversals.
"""


def _reverse(nums, lo, hi):
    """Reverse nums[lo:hi + 1] in place."""
    while lo < hi:
        nums[lo], nums[hi] = nums[hi], nums[lo]
        lo += 1
        hi -= 1


def rotate(nums, k):
    """Rotate nums right by k steps in place and return it."""
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    if k == 0:
        return nums
    _reverse(nums, 0, n - 1)      # whole list
    _reverse(nums, 0, k - 1)      # first k elements
    _reverse(nums, k, n - 1)      # the rest
    return nums


if __name__ == "__main__":
    print(rotate([1, 2, 3, 4, 5, 6, 7], 3))
    print(rotate([-1, -100, 3, 99], 2))

    assert rotate([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
    assert rotate([1, 2, 3], 0) == [1, 2, 3]
    assert rotate([1, 2, 3], 3) == [1, 2, 3]
    assert rotate([1, 2, 3], 4) == [3, 1, 2]
    assert rotate([], 5) == []
    assert rotate([42], 10) == [42]
    print("All self-tests passed.")
