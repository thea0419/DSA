"""
Problem: Subarray Sum Equals K (LeetCode #560, Medium)

Description:
Given an array of integers `nums` and an integer `k`, return the total
number of contiguous subarrays whose elements sum to exactly `k`. Elements
can be negative, zero, or positive.
Example: nums = [1,1,1], k = 2 -> 2 (the subarrays [1,1] at indices 0-1 and
1-2 both sum to 2).

Approach:
Track a running prefix sum while scanning left to right, and a hash map
counting how many times each prefix-sum value has occurred so far
(including a base case of prefix sum 0 occurring once, for subarrays that
start at index 0). For a subarray ending at the current index to sum to k,
there must be an earlier prefix sum equal to `current_prefix_sum - k`; the
map tells us in O(1) how many such earlier positions exist, and we add that
count to the running total. Then record the current prefix sum in the map
before moving on. This avoids the brute-force O(n^2) approach of summing
every subarray directly.

Time Complexity: O(n) — one pass through the array, O(1) map operations
per element.
Space Complexity: O(n) — the map can hold up to n distinct prefix sums.
"""

from collections import defaultdict
from typing import List


def subarray_sum(nums: List[int], k: int) -> int:
    """Return the count of contiguous subarrays that sum to k."""
    prefix_sum_counts = defaultdict(int)
    prefix_sum_counts[0] = 1  # empty prefix, needed for subarrays starting at index 0

    running_sum = 0
    count = 0

    for num in nums:
        running_sum += num
        count += prefix_sum_counts[running_sum - k]
        prefix_sum_counts[running_sum] += 1

    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2  # [1,2] and [3]
    assert subarray_sum([], 0) == 0  # edge case: empty array
    assert subarray_sum([1], 0) == 0  # edge case: single element, no match
    assert subarray_sum([1, -1, 0], 0) == 3  # tricky: negatives and zero, [1,-1],[0],[1,-1,0]
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4  # mixed positive/negative
    print("All tests passed.")
