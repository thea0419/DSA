"""
Problem: Trapping Rain Water (LeetCode #42, Hard)

Description:
Given `n` non-negative integers representing an elevation map where the
width of each bar is 1, compute how much water it can trap after raining.
Example: height = [0,1,0,2,1,0,1,3,2,1,2,1] -> 6 units of water are
trapped between the bars.

Approach:
The water trapped above index i is
`min(max_height_to_the_left(i), max_height_to_the_right(i)) - height[i]`
(clamped at 0). Instead of precomputing left-max and right-max arrays
(O(n) space), use two pointers starting at both ends with two running
maxima, `left_max` and `right_max`. At each step, advance the pointer on
the side with the smaller running max, because that side's water level is
guaranteed to be bounded by its own running max (the other side already has
a taller or equal wall). This two-pointer trick gets O(n) time with O(1)
space instead of the O(n) space prefix/suffix-max approach.

Time Complexity: O(n) — each pointer moves at most n times total.
Space Complexity: O(1) — only a few running variables, no auxiliary arrays.
"""

from typing import List


def trap(height: List[int]) -> int:
    """Return the total units of rain water trapped between the bars."""
    if not height:
        return 0

    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]
    total_water = 0

    while left < right:
        if left_max <= right_max:
            left += 1
            left_max = max(left_max, height[left])
            total_water += left_max - height[left]
        else:
            right -= 1
            right_max = max(right_max, height[right])
            total_water += right_max - height[right]

    return total_water


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([]) == 0  # edge case: empty elevation map
    assert trap([1]) == 0  # edge case: single bar, no basin possible
    assert trap([5, 4, 3, 2, 1]) == 0  # strictly decreasing, no water trapped
    assert trap([1, 2, 3, 4, 5]) == 0  # strictly increasing, no water trapped
    assert trap([3, 0, 3]) == 3  # simple symmetric basin
    print("All tests passed.")
