"""
Problem: Two Sum II - Input Array Is Sorted (LeetCode #167, Easy)

Description:
Given a 1-indexed array of integers `numbers` that is already sorted in
non-decreasing order, find two numbers such that they add up to a specific
`target`. Return the indices of the two numbers (1-indexed) as
`[index1, index2]` where `index1 < index2`. There is exactly one solution,
and you may not use the same element twice.
Example: numbers = [2,7,11,15], target = 9 -> [1,2], since
numbers[0] + numbers[1] == 9.

Approach:
Because the array is sorted, use two pointers starting at the left and
right ends. If the sum of the two pointed-at values is too small, the left
pointer must move right (to increase the sum); if too large, the right
pointer must move left (to decrease the sum). This works because the array
is sorted: moving the "wrong" pointer could never fix an over/undershoot.
This gives an O(n) single pass instead of the brute-force O(n^2) pair check
or an O(n log n) hash-map-free binary search per element.

Time Complexity: O(n) — the two pointers together traverse the array once.
Space Complexity: O(1) — only two index variables are used.
"""

from typing import List


def two_sum(numbers: List[int], target: int) -> List[int]:
    """Return 1-indexed positions of the two numbers that sum to target."""
    left, right = 0, len(numbers) - 1

    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return [left + 1, right + 1]
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    raise ValueError("No two numbers sum to target")  # guaranteed not to hit


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum([2, 3, 4], 6) == [1, 3]
    assert two_sum([-1, 0], -1) == [1, 2]  # edge case: negative numbers
    assert two_sum([1, 2, 3, 4, 4, 9, 56, 90], 8) == [4, 5]  # duplicate values
    assert two_sum([5, 25, 75], 100) == [2, 3]  # target hit at the far end
    print("All tests passed.")
