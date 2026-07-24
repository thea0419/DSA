"""
Problem: Search in Rotated Sorted Array (LeetCode #33, Medium)

Description:
An array of distinct integers, originally sorted in ascending order, has
been rotated at some unknown pivot (e.g. [0,1,2,4,5,6,7] might become
[4,5,6,7,0,1,2]). Given the rotated array `nums` and a `target`, return the
index of `target` in `nums`, or -1 if not present. The algorithm must run
in O(log n) time. Example: nums = [4,5,6,7,0,1,2], target = 0 -> return 4.

Approach:
Even though the array isn't globally sorted, at least one half of any
[lo, hi] window is always properly sorted (since only one rotation point
exists). Modify binary search: at each step, determine which half
(lo..mid or mid..hi) is sorted by comparing nums[lo] to nums[mid]. Then
check whether the target falls within that sorted half's value range —
if so, recurse into it; otherwise, the target must be in the other half.
This preserves O(log n) by still halving the search space every step,
just with an extra branch to figure out which half is safe to
range-check. A brute-force linear scan works in O(n) but ignores the
problem's explicit complexity requirement.

Time Complexity: O(log n) — one of the two halves is discarded every iteration.
Space Complexity: O(1) — only a few index variables are used.
"""

from typing import List


def search(nums: List[int], target: int) -> int:
    """Return the index of target in the rotated sorted array, or -1 if absent."""
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid

        if nums[lo] <= nums[mid]:
            # Left half [lo, mid] is sorted.
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            # Right half [mid, hi] is sorted.
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    return -1


if __name__ == "__main__":
    # Normal case.
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4

    # Edge case: target not present.
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1

    # Edge case: empty array.
    assert search([], 5) == -1

    # Edge case: not rotated at all (pivot at index 0).
    assert search([1, 2, 3, 4, 5], 3) == 2

    # Edge case: single element, hit and miss.
    assert search([1], 1) == 0
    assert search([1], 0) == -1

    # Tricky case: rotation point right before the target, and target equal
    # to the smallest element in the rotated array.
    assert search([6, 7, 0, 1, 2, 4, 5], 0) == 2
    assert search([5, 1, 3], 5) == 0

    print("All tests passed.")
