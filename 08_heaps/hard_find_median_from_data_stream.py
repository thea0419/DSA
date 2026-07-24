"""
Problem: Find Median from Data Stream (LeetCode #295, Hard)

Description:
Design a data structure that supports adding integers one at a time from a
stream and, at any point, efficiently returning the median of all elements
added so far. Implement a `MedianFinder` class with `add_num(num)` to insert
a value and `find_median()` to return the current median (the average of
the two middle values if the count is even, or the single middle value if
odd). Example: after adding 1, 2, the median is 1.5; after adding 3, the
median is 2.

Approach:
Maintain two heaps that together always hold all numbers seen so far,
split at the midpoint: a max-heap `lower` for the smaller half (simulated
with negated values in Python's min-heap) and a min-heap `upper` for the
larger half. Every insert goes into `lower` first, then the largest of
`lower` is moved to `upper` to preserve the max(lower) <= min(upper)
ordering; finally, if `upper` grows larger than `lower`, one element is
moved back. This keeps the two heaps balanced in size (differing by at most
one), so the median is either the top of the larger heap, or the average of
both tops when they're equal in size. The brute-force alternative — keeping
a sorted list and inserting with `bisect.insort` — costs O(n) per insertion
due to shifting; the two-heap approach reduces that to O(log n).

Time Complexity: add_num is O(log n) (heap push/pop); find_median is O(1).
Space Complexity: O(n) — every inserted number is stored in one of the two heaps.
"""

import heapq
from typing import List


class MedianFinder:
    """Maintains a running median over a stream of integers using two heaps."""

    def __init__(self):
        self.lower = []  # max-heap (negated values): holds the smaller half
        self.upper = []  # min-heap: holds the larger half

    def add_num(self, num: int) -> None:
        # Always push to the max-heap first, then rebalance by moving its
        # largest element into the min-heap.
        heapq.heappush(self.lower, -num)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))

        # If the min-heap grew too large, move its smallest back over.
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def find_median(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2.0


if __name__ == "__main__":
    # Normal case, following the classic example step by step.
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0

    # Edge case: single element.
    mf2 = MedianFinder()
    mf2.add_num(42)
    assert mf2.find_median() == 42.0

    # Tricky case: numbers arriving in descending order, including duplicates
    # and negatives, to stress the rebalancing logic.
    mf3 = MedianFinder()
    sequence = [5, -1, 5, -1, 0]
    expected_medians = []
    running: List[int] = []
    for n in sequence:
        running.append(n)
        running.sort()
        m = len(running)
        if m % 2 == 1:
            expected_medians.append(float(running[m // 2]))
        else:
            expected_medians.append((running[m // 2 - 1] + running[m // 2]) / 2.0)

    actual_medians = []
    for n in sequence:
        mf3.add_num(n)
        actual_medians.append(mf3.find_median())

    assert actual_medians == expected_medians

    print("All tests passed.")
