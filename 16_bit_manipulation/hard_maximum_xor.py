"""
Problem: Maximum XOR of Two Numbers in an Array
(LeetCode #421, officially Medium — used here as our "hard" bit-manipulation
slot since a trie-over-bits approach is the most advanced commonly-asked
technique in this topic)

Description:
Given an integer array nums, return the maximum possible value of
nums[i] XOR nums[j] where 0 <= i, j < len(nums). For example,
nums = [3, 10, 5, 25, 2, 8] -> 28 (since 5 XOR 25 = 28).

Approach:
The brute-force approach checks every pair in O(n^2). We can do better by
building a binary trie where each number is inserted bit by bit from the
most significant bit (MSB) to the least significant bit (here we use 31
bits, enough for typical LeetCode constraints up to ~2^31). Each trie node
has up to two children: 0 and 1. After inserting all numbers, for each
number we greedily walk the trie trying, at every bit position, to go to
the *opposite* bit of the current number's bit at that position (since
XOR-ing two different bits produces 1, maximizing the result from the
MSB down, which dominates the final value the most). If the opposite-bit
child doesn't exist, we're forced to take the same-bit child instead. This
greedy trie walk finds, for each number, the other number in the set that
maximizes XOR with it in O(bits) time, so overall this is O(n * bits)
instead of O(n^2).

Time Complexity: O(n * b) — b = number of bits (31 here); build + query trie for each of n numbers.
Space Complexity: O(n * b) — trie nodes created while inserting n numbers of b bits each.
"""

from typing import List, Optional, Dict

BITS = 31  # sufficient for non-negative 32-bit integers as used by this problem


class _TrieNode:
    __slots__ = ("children",)

    def __init__(self) -> None:
        self.children: Dict[int, "_TrieNode"] = {}


def find_maximum_xor(nums: List[int]) -> int:
    """Return the maximum XOR value achievable between any two numbers in nums."""
    if len(nums) < 2:
        return 0

    root = _TrieNode()

    def insert(num: int) -> None:
        node = root
        for i in range(BITS, -1, -1):
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = _TrieNode()
            node = node.children[bit]

    def query_max_xor(num: int) -> int:
        node = root
        result = 0
        for i in range(BITS, -1, -1):
            bit = (num >> i) & 1
            desired = 1 - bit  # opposite bit maximizes this position's XOR contribution
            if desired in node.children:
                result |= (1 << i)
                node = node.children[desired]
            else:
                node = node.children[bit]
        return result

    insert(nums[0])
    best = 0
    for num in nums[1:]:
        best = max(best, query_max_xor(num))
        insert(num)
    return best


if __name__ == "__main__":
    assert find_maximum_xor([3, 10, 5, 25, 2, 8]) == 28
    assert find_maximum_xor([0]) == 0  # edge case: single element, no pair exists
    assert find_maximum_xor([0, 0]) == 0  # edge case: identical values XOR to 0
    assert find_maximum_xor([2, 4]) == 6  # 2 (010) XOR 4 (100) = 6 (110)
    assert find_maximum_xor(
        [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]
    ) == 127  # larger known LeetCode test case
    print("All tests passed.")
