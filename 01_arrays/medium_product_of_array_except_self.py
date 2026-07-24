"""
Problem: Product of Array Except Self (LeetCode #238, Medium)

Description:
Given an integer array `nums`, return an array `answer` such that
`answer[i]` is equal to the product of all elements of `nums` except
`nums[i]`. The algorithm must run in O(n) time and must not use the
division operator. Example: nums = [1,2,3,4] -> answer = [24,12,8,6]
(24 = 2*3*4, 12 = 1*3*4, 8 = 1*2*4, 6 = 1*2*3).

Approach:
For each index i, answer[i] is the product of everything to its left times
everything to its right. Build a "prefix product" pass left-to-right where
answer[i] holds the product of all elements before i, then do a second pass
right-to-left multiplying in the "suffix product" (product of all elements
after i) using a single running variable instead of a second array. This
avoids division entirely (which would fail on zeros) and only needs O(1)
extra space beyond the output array. A naive approach would recompute the
product for each index in O(n) time each, giving O(n^2) overall.

Time Complexity: O(n) — two linear passes over the array.
Space Complexity: O(1) extra — the output array doesn't count toward extra
space; only one running suffix-product variable is used.
"""

from typing import List


def product_except_self(nums: List[int]) -> List[int]:
    """Return an array where each element is the product of all others."""
    n = len(nums)
    answer = [1] * n

    # First pass: answer[i] = product of all elements to the left of i.
    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    # Second pass: multiply in the product of all elements to the right of i.
    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


if __name__ == "__main__":
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]  # zero in input
    assert product_except_self([2, 3]) == [3, 2]  # smallest valid input
    assert product_except_self([0, 0]) == [0, 0]  # two zeros -> all zero
    assert product_except_self([1, 1, 1, 1]) == [1, 1, 1, 1]
    assert product_except_self([-2, -3, -4]) == [12, 8, 6]  # negative numbers
    print("All tests passed.")
