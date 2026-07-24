"""
Problem: Counting Bits (LeetCode #338, Medium)

Description:
Given an integer n, return an array ans of length n + 1 such that for each
i (0 <= i <= n), ans[i] is the number of 1's (set bits) in the binary
representation of i. For example, n = 5 -> [0, 1, 1, 2, 1, 2] since
0=0b000 (0 bits), 1=0b001 (1), 2=0b010 (1), 3=0b011 (2), 4=0b100 (1),
5=0b101 (2).

Approach:
Use DP building on the observation that any integer i can be obtained by
taking i >> 1 (i.e. i with its lowest bit removed) and then adding back
the lowest bit i & 1. The number of set bits in i therefore equals the
number of set bits in i >> 1 plus whether i's lowest bit is 1:
bits[i] = bits[i >> 1] + (i & 1). Since i >> 1 < i, this smaller subproblem
is already computed earlier in the same left-to-right pass. This avoids
the brute-force approach of counting bits for each i independently (e.g.
via Brian Kernighan's n & (n-1) trick in a loop per i), which would cost
O(n log n) instead of O(n) total.

Time Complexity: O(n) — each ans[i] computed in O(1) from an already-known smaller value.
Space Complexity: O(n) — the output array itself (no extra structures beyond it).
"""

from typing import List, Optional


def count_bits(n: int) -> List[int]:
    """Return an array where ans[i] is the number of set bits in i, for 0 <= i <= n."""
    ans = [0] * (n + 1)
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)
    return ans


if __name__ == "__main__":
    assert count_bits(5) == [0, 1, 1, 2, 1, 2]
    assert count_bits(0) == [0]  # edge case: only zero itself
    assert count_bits(1) == [0, 1]  # smallest non-trivial case
    assert count_bits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]  # power of two tail (8 = 0b1000)
    assert count_bits(15) == [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4]  # all 4-bit patterns
    print("All tests passed.")
