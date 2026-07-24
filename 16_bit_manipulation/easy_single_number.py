"""
Problem: Single Number (LeetCode #136, Easy)

Description:
Given a non-empty array of integers nums, every element appears exactly
twice except for one element which appears only once. Find that single
element. The algorithm must run in linear time and use only constant extra
space. For example, nums = [4, 1, 2, 1, 2] -> 4.

Approach:
XOR every number in the array together. XOR is commutative and
associative, and x ^ x == 0 while x ^ 0 == x. So when every duplicated
value is XOR-ed with its pair, those pairs cancel out to 0, leaving only
the single unpaired value XOR-ed with 0, which is itself. A brute-force
approach using a hash set/counter would also work in O(n) time but needs
O(n) extra space; XOR achieves the same time bound with O(1) space, which
is exactly what the problem demands.

Time Complexity: O(n) — one pass XOR-ing every element.
Space Complexity: O(1) — a single accumulator variable.
"""

from typing import List, Optional


def single_number(nums: List[int]) -> int:
    """Return the element that appears exactly once while all others appear twice."""
    result = 0
    for num in nums:
        result ^= num
    return result


if __name__ == "__main__":
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([2, 2, 1]) == 1
    assert single_number([1]) == 1  # edge case: single-element array
    assert single_number([-1, -1, -2]) == -2  # tricky: negative numbers via two's complement XOR
    assert single_number([0, 1, 0]) == 1  # edge case: zero as a duplicated value
    print("All tests passed.")
