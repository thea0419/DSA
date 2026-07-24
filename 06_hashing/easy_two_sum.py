"""
Problem: Two Sum (LeetCode #1, Easy)

Description:
Given an array of integers `nums` and an integer `target`, return the
indices of the two numbers that add up to `target`. Each input has exactly
one solution, and the same element cannot be used twice. The order of the
returned indices does not matter.
Example: nums = [2,7,11,15], target = 9 -> [0,1], since
nums[0] + nums[1] == 9.

Approach:
Scan the array once while maintaining a hash map from value to index for
everything seen so far. For each element, compute its complement
(`target - nums[i]`) and check whether that complement is already in the
map — if so, we've found the pair immediately. Otherwise, record the
current value and index and continue. This avoids the brute-force
nested-loop approach of checking every pair (O(n^2)), reducing it to a
single O(n) pass by trading a small amount of space for the ability to
answer "have I seen the complement?" in O(1).

Time Complexity: O(n) — one pass through the array.
Space Complexity: O(n) — the hash map stores up to n value-to-index entries.
"""

from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """Return indices of the two numbers in nums that add up to target."""
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    raise ValueError("No two sum solution exists")  # guaranteed not to hit


if __name__ == "__main__":
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]
    assert sorted(two_sum([3, 3], 6)) == [0, 1]  # duplicate values sum to target
    assert sorted(two_sum([-3, 4, 3, 90], 0)) == [0, 2]  # negative numbers
    assert sorted(two_sum([1, 5, 5, 11], 10)) == [1, 2]  # tricky: adjacent duplicates
    print("All tests passed.")
