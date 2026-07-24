"""
Problem: Meeting Rooms (LeetCode #252, Easy — note: this is a paywalled
/premium LeetCode problem; the statement below is the well-known public
description commonly used for interview prep)

Description:
Given an array of meeting time intervals where intervals[i] = [start_i,
end_i], determine if a person could attend all meetings (i.e. no two
meetings overlap). For example, intervals = [[0, 30], [5, 10], [15, 20]]
-> False (the meeting [0,30] overlaps both [5,10] and [15,20]);
intervals = [[7, 10], [2, 4]] -> True (no overlap once sorted).

Approach:
Sort the intervals by start time. Once sorted, if any interval's start
time is strictly before the previous interval's end time, the two
meetings overlap and the person cannot attend both, so return False
immediately. If we scan through every consecutive pair without finding an
overlap, every meeting can be attended, so return True. Sorting is what
makes a single linear scan sufficient instead of comparing every pair of
intervals directly, which would cost O(n^2).

Time Complexity: O(n log n) — dominated by sorting; the scan itself is O(n).
Space Complexity: O(1) extra — ignoring the space used by the sort itself.
"""

from typing import List, Optional


def can_attend_meetings(intervals: List[List[int]]) -> bool:
    """Return True if a person can attend every meeting without any overlap."""
    intervals.sort(key=lambda interval: interval[0])
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i - 1][1]:
            return False
    return True


if __name__ == "__main__":
    assert can_attend_meetings([[0, 30], [5, 10], [15, 20]]) is False
    assert can_attend_meetings([[7, 10], [2, 4]]) is True
    assert can_attend_meetings([]) is True  # edge case: no meetings at all
    assert can_attend_meetings([[5, 8]]) is True  # edge case: single meeting
    assert can_attend_meetings([[1, 5], [5, 10]]) is True  # touching endpoints, not overlapping
    assert can_attend_meetings([[1, 10], [2, 3], [4, 5]]) is False  # tricky: nested intervals
    print("All tests passed.")
