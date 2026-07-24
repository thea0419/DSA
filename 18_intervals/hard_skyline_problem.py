"""
Problem: The Skyline Problem (LeetCode #218, Hard)

Description:
A city's skyline is the outer contour of the silhouette formed by all the
buildings when viewed from a distance. Given buildings[i] = [left_i,
right_i, height_i], return the skyline as a list of "key points"
[x, height] sorted by x, where each key point marks a position at which
the skyline's height changes (the skyline ends with a key point at height
0, marking where the rightmost building ends). For example,
buildings = [[2,9,10],[3,7,15],[5,12,12],[15,20,10],[19,24,8]] ->
[[2,10],[3,15],[7,12],[12,0],[15,10],[20,8],[24,0]].

Approach:
Use a sweep line over x-coordinates combined with a max-heap of currently
"active" building heights. Turn every building into two events: a start
event (left, -height, right) and an end event (right, height, 0) — encoding
the start height as negative makes it sort before end events at the same x
and makes taller buildings pop to the top of a min-heap sorted ascending
(since -height is smallest for the tallest building). Sort all events by
(x, height). Sweep left to right: push new buildings onto the heap as
their start events are reached, and lazily discard heap entries whose
building has already ended (its stored end coordinate <= current x) before
reading the current max height off the top of the heap. Whenever the
current max height differs from the last recorded skyline height, that x
is a new key point. Lazy deletion (rather than eagerly removing from the
heap on every end event) keeps each heap operation O(log n) instead of
needing an O(n) heap-search-and-remove.

Time Complexity: O(n log n) — 2n events, each involving O(log n) heap push/pop.
Space Complexity: O(n) — heap holds at most n active buildings; events list holds 2n entries.
"""

import heapq
from typing import List, Optional, Tuple


def get_skyline(buildings: List[List[int]]) -> List[List[int]]:
    """Return the skyline silhouette as a list of [x, height] key points."""
    if not buildings:
        return []

    events: List[Tuple[int, int, int]] = []
    for left, right, height in buildings:
        events.append((left, -height, right))  # start: negative height sorts first & tallest-first
        events.append((right, height, 0))       # end: positive height marker

    events.sort()

    result: List[List[int]] = []
    # min-heap of (-height, end); ground level sentinel never expires
    live: List[Tuple[int, float]] = [(0, float("inf"))]

    for x, h_marker, r in events:
        if h_marker < 0:
            heapq.heappush(live, (h_marker, r))

        # lazily discard buildings that have already ended by position x
        while live[0][1] <= x:
            heapq.heappop(live)

        current_height = -live[0][0]
        if not result or result[-1][1] != current_height:
            result.append([x, current_height])

    return result


if __name__ == "__main__":
    assert get_skyline([[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]) == [
        [2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0],
    ]
    assert get_skyline([[0, 2, 3], [2, 5, 3]]) == [[0, 3], [5, 0]]  # adjacent equal-height buildings merge
    assert get_skyline([]) == []  # edge case: no buildings
    assert get_skyline([[0, 1, 1]]) == [[0, 1], [1, 0]]  # edge case: single building
    assert get_skyline([[1, 5, 3], [2, 4, 4], [3, 6, 2]]) == [
        [1, 3], [2, 4], [4, 3], [5, 2], [6, 0],
    ]  # tricky: nested and overlapping buildings of varying height
    print("All tests passed.")
