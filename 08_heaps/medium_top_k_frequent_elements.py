"""
Problem: Top K Frequent Elements (LeetCode #347, Medium)

Description:
Given an integer array `nums` and an integer `k`, return the `k` most
frequently occurring elements, in any order. It is guaranteed the answer is
unique. Example: nums = [1,1,1,2,2,3], k = 2 -> the counts are {1: 3, 2: 2,
3: 1}, so the two most frequent elements are [1, 2].

Approach:
First count occurrences with a hash map (O(n)). Then, rather than fully
sorting all distinct values by frequency (O(u log u) where u is the number
of unique values), maintain a min-heap of size k over (frequency, value)
pairs: push each unique value's count, and whenever the heap exceeds size k,
pop the smallest. At the end the heap holds exactly the k most frequent
elements. This is the classic "fixed-size heap" top-k pattern, giving
O(u log k) instead of O(u log u) — a meaningful win when k is small relative
to the number of unique elements.

Time Complexity: O(n + u log k) — O(n) to count, O(u log k) to maintain the size-k heap over u unique values.
Space Complexity: O(u) — the counter and heap both hold at most u unique values.
"""

import heapq
from collections import Counter
from typing import List


def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Return the k most frequent elements in nums."""
    counts = Counter(nums)

    min_heap = []  # entries: (frequency, value)
    for value, freq in counts.items():
        heapq.heappush(min_heap, (freq, value))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [value for _, value in min_heap]


if __name__ == "__main__":
    # Normal case (order doesn't matter, so compare as sets).
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}

    # Edge case: k equals number of unique elements.
    assert set(top_k_frequent([1], 1)) == {1}

    # Edge case: all elements have the same frequency; any 2 of {4,5,6} are valid.
    result = top_k_frequent([4, 5, 6], 2)
    assert len(result) == 2 and set(result).issubset({4, 5, 6})

    # Tricky case: negative numbers and a tie broken correctly by heap size.
    assert set(top_k_frequent([-1, -1, -2, -2, -2, 3], 2)) == {-2, -1}

    print("All tests passed.")
