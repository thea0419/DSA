"""
Problem: First Missing Positive (LeetCode #41, Hard)

Description:
Given an unsorted integer array `nums`, return the smallest missing
positive integer. The algorithm must run in O(n) time and use O(1)
auxiliary space. Example: nums = [3,4,-1,1] -> 2, since 1 is present but 2
is missing. nums = [1,2,0] -> 3, since 1 and 2 are present but 3 is missing.

Approach:
The answer must lie in the range [1, n+1] where n = len(nums): if all of
1..n were present, the answer would be n+1; otherwise it's the smallest gap
within 1..n. This lets us use the array itself as a hash set (index-based
hashing) instead of allocating a real hash set, satisfying the O(1) space
constraint. Use cyclic in-place placement: for each position, while its
value v is in range [1, n] and not already in its "home" position (index
v-1), swap it there. After this pass, index i holds value i+1 if that value
was present in the array. A final scan finds the first index where
nums[i] != i+1 — that i+1 is the answer; if all positions match, the answer
is n+1. A brute-force approach would use a hash set of all present values
and then probe 1, 2, 3, ... for membership, which uses O(n) extra space
instead of O(1).

Time Complexity: O(n) — each value is swapped into place at most once, so
the placement loop does O(n) total work despite the nested-looking while.
Space Complexity: O(1) — the input array is reused as the hash structure,
no extra data structure is allocated.
"""

from typing import List


def first_missing_positive(nums: List[int]) -> int:
    """Return the smallest missing positive integer, in O(n) time, O(1) space."""
    n = len(nums)

    for i in range(n):
        # Keep swapping nums[i] into its "home" index (value v goes to index v-1)
        # as long as it belongs in range and isn't already correctly placed.
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            target = nums[i] - 1
            nums[i], nums[target] = nums[target], nums[i]

    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    return n + 1


if __name__ == "__main__":
    assert first_missing_positive([3, 4, -1, 1]) == 2
    assert first_missing_positive([1, 2, 0]) == 3
    assert first_missing_positive([7, 8, 9, 11, 12]) == 1  # no small positives present
    assert first_missing_positive([]) == 1  # edge case: empty array
    assert first_missing_positive([1]) == 2  # edge case: single element present
    assert first_missing_positive([1, 1]) == 2  # tricky: duplicate values
    assert first_missing_positive([2, 2, 2, 2]) == 1  # tricky: all duplicates, missing 1
    assert first_missing_positive([1, 2, 3, 4, 5]) == 6  # dense run, answer is n+1
    print("All tests passed.")
