"""
Problem: Merge Intervals (LeetCode #56, Medium)

Description:
Given an array of intervals where intervals[i] = [start_i, end_i], merge
all overlapping intervals and return an array of the non-overlapping
intervals that cover all the intervals in the input. For example,
intervals = [[1, 3], [2, 6], [8, 10], [15, 18]] ->
[[1, 6], [8, 10], [15, 18]] (since [1,3] and [2,6] overlap and merge into
[1,6]).

Approach:
Sort intervals by start time so that any intervals that could possibly
overlap end up adjacent in the sorted order. Then scan left to right,
keeping a "current merged interval" (initialized to the first interval).
For each subsequent interval, if its start is less than or equal to the
current merged interval's end, they overlap (or touch), so extend the
current merged interval's end to the max of the two ends. Otherwise the
current interval starts a new, disjoint merged group — push the completed
current interval to the result and start a new current interval. This
single pass after sorting avoids the brute-force approach of repeatedly
scanning for any overlapping pair and merging until no pairs overlap,
which would cost more than O(n log n) in the worst case.

Time Complexity: O(n log n) — dominated by sorting; the merge scan itself is O(n).
Space Complexity: O(n) — output list of merged intervals (ignoring sort space).
"""

from typing import List, Optional


def merge(intervals: List[List[int]]) -> List[List[int]]:
    """Merge all overlapping intervals and return the resulting disjoint intervals."""
    if not intervals:
        return []

    intervals = sorted(intervals, key=lambda interval: interval[0])
    result: List[List[int]] = [intervals[0][:]]

    for start, end in intervals[1:]:
        last = result[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            result.append([start, end])

    return result


if __name__ == "__main__":
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]  # touching endpoints count as overlapping
    assert merge([]) == []  # edge case: no intervals
    assert merge([[1, 4]]) == [[1, 4]]  # edge case: single interval
    assert merge([[1, 4], [0, 4]]) == [[0, 4]]  # unsorted input, must sort first
    assert merge([[1, 4], [2, 3]]) == [[1, 4]]  # tricky: fully nested interval absorbed
    print("All tests passed.")
