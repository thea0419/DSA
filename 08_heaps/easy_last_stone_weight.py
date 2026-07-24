"""
Problem: Last Stone Weight (LeetCode #1046, Easy)

Description:
You are given an array of integers `stones` where each element represents
the weight of a stone. On each turn, choose the two heaviest stones and
smash them together. If both stones have the same weight, both are
destroyed. If they differ, the lighter stone is destroyed and the heavier
one's new weight becomes (heavier - lighter). Repeat until at most one stone
remains, and return that stone's weight (or 0 if none remain). Example:
stones = [2,7,4,1,8,1] -> smash 8&7 -> 1; smash 4&2 -> 2; smash 2&1 -> 1;
smash 1&1 -> 0. Result: 1.

Approach:
Repeatedly finding the two largest elements is exactly what a max-heap is
for. Push all stone weights onto a max-heap (simulated in Python by negating
values, since `heapq` is a min-heap). On each iteration, pop the two largest
stones, smash them, and if a remainder is left, push it back. Stop when at
most one stone remains. This avoids re-sorting the whole array on every
turn, which a naive brute-force approach (sort, take top two, repeat) would
do in O(n^2 log n).

Time Complexity: O(n log n) — each of the up to n pushes/pops costs O(log n).
Space Complexity: O(n) — the heap holds up to n stones.
"""

import heapq
from typing import List


def last_stone_weight(stones: List[int]) -> int:
    """Return the weight of the last remaining stone (0 if none remain)."""
    max_heap = [-w for w in stones]
    heapq.heapify(max_heap)

    while len(max_heap) > 1:
        heaviest = -heapq.heappop(max_heap)
        second = -heapq.heappop(max_heap)
        if heaviest != second:
            heapq.heappush(max_heap, -(heaviest - second))

    return -max_heap[0] if max_heap else 0


if __name__ == "__main__":
    # Normal case.
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1

    # Edge case: single stone.
    assert last_stone_weight([5]) == 5

    # Edge case: empty list.
    assert last_stone_weight([]) == 0

    # Tricky case: all stones cancel out to exactly zero.
    assert last_stone_weight([3, 3]) == 0
    assert last_stone_weight([2, 2, 1, 1]) == 0

    print("All tests passed.")
