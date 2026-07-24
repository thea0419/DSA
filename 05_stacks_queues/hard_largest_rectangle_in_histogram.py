"""
Problem: Largest Rectangle in Histogram (LeetCode #84, Hard)

Description:
Given an array `heights` representing the heights of bars in a histogram
where each bar has width 1, find the area of the largest rectangle that can
be formed within the histogram's bounds.
Example: heights = [2,1,5,6,2,3] -> 10, from the rectangle formed by bars
of height 5 and 6 (indices 2-3, width 2, height 5 -> 10).

Approach:
Use a monotonic increasing stack of bar indices. For each bar, if it is
shorter than the bar on top of the stack, that taller bar can no longer
extend rightward, so pop it and compute the maximum rectangle with that
popped bar as the limiting height: its width spans from just after the new
stack top (the nearest shorter bar to the left) to the current index
(the nearest shorter bar to the right, exclusive). Push a sentinel height of
0 at the end to flush any bars still on the stack. This finds, for every
bar, the maximum width it can span as the shortest bar in O(n) total work,
versus the brute-force approach of checking every (left, right) pair or
expanding outward from every bar in O(n^2).

Time Complexity: O(n) — each index is pushed and popped from the stack
exactly once.
Space Complexity: O(n) — the stack can hold up to n+1 indices (including
the sentinel pass).
"""

from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    """Return the area of the largest rectangle in the histogram."""
    stack = []  # indices of bars in increasing height order
    max_area = 0

    # Append a sentinel of height 0 to force all remaining bars to be
    # popped and resolved by the end of the loop.
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            # Width spans from the new stack top (exclusive) to i (exclusive).
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)

    return max_area


if __name__ == "__main__":
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    assert largest_rectangle_area([]) == 0  # edge case: empty histogram
    assert largest_rectangle_area([5]) == 5  # edge case: single bar
    assert largest_rectangle_area([1, 1, 1, 1]) == 4  # uniform height, full width
    assert largest_rectangle_area([6, 5, 4, 3, 2, 1]) == 12  # strictly decreasing
    assert largest_rectangle_area([1, 2, 3, 4, 5]) == 9  # strictly increasing
    print("All tests passed.")
