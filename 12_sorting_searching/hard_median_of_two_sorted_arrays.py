"""
Problem: Median of Two Sorted Arrays (LeetCode #4, Hard)

Description:
Given two sorted arrays `nums1` and `nums2` of sizes m and n, return the
median of the combined sorted array, in O(log(m+n)) time. Example:
nums1 = [1,3], nums2 = [2] -> merged is [1,2,3], median = 2. Example:
nums1 = [1,2], nums2 = [3,4] -> merged is [1,2,3,4], median = (2+3)/2 = 2.5.

Approach:
Merging the arrays and taking the middle would cost O(m+n), too slow for
the required bound. Instead, binary search on the *partition point* of the
smaller array (always binary search the smaller of the two to keep the
range tight). A "partition" splits both arrays into a combined left half
and right half of equal (or near-equal, if total length is odd) size; the
partition is valid when every element in the combined left half is <=
every element in the combined right half, i.e.
max(left of nums1, left of nums2) <= min(right of nums1, right of nums2).
Binary search the partition index in nums1; the corresponding partition
index in nums2 is determined by the fixed total left-half size. Adjust the
partition based on which side violates the ordering. Once a valid partition
is found, the median is computed directly from the four boundary values
(handling even/odd total length, and using +/-infinity sentinels for
partitions that fall at an array's edge).

Time Complexity: O(log(min(m, n))) — binary search runs over the smaller array's index range.
Space Complexity: O(1) — only a handful of index/value variables are used.
"""

from typing import List


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    """Return the median of the two combined sorted arrays."""
    # Always binary search the smaller array to keep the range minimal.
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    m, n = len(nums1), len(nums2)
    total_left = (m + n + 1) // 2  # size of the combined left half

    lo, hi = 0, m
    while lo <= hi:
        partition1 = lo + (hi - lo) // 2
        partition2 = total_left - partition1

        # Boundary values around the partition, using infinities for edges.
        left1 = nums1[partition1 - 1] if partition1 > 0 else float("-inf")
        right1 = nums1[partition1] if partition1 < m else float("inf")
        left2 = nums2[partition2 - 1] if partition2 > 0 else float("-inf")
        right2 = nums2[partition2] if partition2 < n else float("inf")

        if left1 <= right2 and left2 <= right1:
            # Valid partition found.
            if (m + n) % 2 == 1:
                return float(max(left1, left2))
            return (max(left1, left2) + min(right1, right2)) / 2.0
        elif left1 > right2:
            # partition1 is too far right; move it left.
            hi = partition1 - 1
        else:
            # partition1 is too far left; move it right.
            lo = partition1 + 1

    raise ValueError("Input arrays are not sorted / valid.")


if __name__ == "__main__":
    # Normal cases from the classic examples.
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5

    # Edge case: one array is empty.
    assert find_median_sorted_arrays([], [1]) == 1.0
    assert find_median_sorted_arrays([2], []) == 2.0

    # Edge case: both arrays are single elements.
    assert find_median_sorted_arrays([1], [2]) == 1.5

    # Tricky case: very unequal sizes, and duplicate values spanning both
    # arrays around the median boundary.
    assert find_median_sorted_arrays([1, 2, 2, 2, 3], [2, 2]) == 2.0
    assert find_median_sorted_arrays(
        [], [1, 2, 3, 4, 5, 6]
    ) == 3.5

    print("All tests passed.")
