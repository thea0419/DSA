"""
Problem: Binary Search (LeetCode #704, Easy)

Description:
Given an array of integers `nums` sorted in ascending order (with distinct
values) and an integer `target`, return the index of `target` in `nums`, or
-1 if it is not present. The algorithm must run in O(log n) time. Example:
nums = [-1,0,3,5,9,12], target = 9 -> return 4 (nums[4] == 9).

Approach:
Maintain a search window [lo, hi] that is guaranteed to contain the target
if it exists. Repeatedly compare the target to the middle element: if equal,
we're done; if the target is larger, the entire left half (including mid)
can be discarded, so move `lo` past it; if smaller, discard the right half
by moving `hi` before it. The loop continues while lo <= hi and halves the
search space every iteration. A brute-force linear scan would find the
target in O(n), but sortedness lets us do far better.

Time Complexity: O(log n) — the search window halves every iteration.
Space Complexity: O(1) — only a few index variables are used.
"""

from typing import List


def binary_search(nums: List[int], target: int) -> int:
    """Return the index of target in the sorted array nums, or -1 if absent."""
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


if __name__ == "__main__":
    # Normal case.
    assert binary_search([-1, 0, 3, 5, 9, 12], 9) == 4

    # Edge case: target not present.
    assert binary_search([-1, 0, 3, 5, 9, 12], 2) == -1

    # Edge case: empty array.
    assert binary_search([], 5) == -1

    # Edge case: single-element array, both hit and miss.
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1

    # Tricky case: target is the first or last element (boundary handling).
    nums = [1, 3, 5, 7, 9, 11]
    assert binary_search(nums, 1) == 0
    assert binary_search(nums, 11) == 5

    print("All tests passed.")
