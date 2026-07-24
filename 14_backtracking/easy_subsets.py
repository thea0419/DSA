"""
Problem: Subsets (LeetCode #78, officially Medium — used here as our
foundational "easy" backtracking slot)

Description:
Given an integer array nums of unique elements, return all possible subsets
(the power set). The solution set must not contain duplicate subsets; order
of subsets/elements does not matter. For example, nums = [1, 2, 3] produces
8 subsets: [], [1], [2], [3], [1,2], [1,3], [2,3], [1,2,3].

Approach:
Use backtracking: build a path incrementally and record it as a valid
subset at every recursion step (not just at the leaves), since every prefix
of choices is itself a valid subset. At each index, recurse once "starting
from" index i to explore all subsets that begin at or after i, and at each
call add the current element to the path, recurse into i+1, then remove it
(backtrack) before moving to i+1 without that element implicitly via the
loop's next iteration. This explores exactly the 2^n combinations of
include/exclude for each element. An alternative iterative approach doubles
the result list by appending nums[i] to every existing subset, which is
simpler but less illustrative of the backtracking template.

Time Complexity: O(2^n * n) — 2^n subsets, each copied in O(n) when recorded.
Space Complexity: O(n) — recursion depth / path length, excluding output storage.
"""

from typing import List, Optional


def subsets(nums: List[int]) -> List[List[int]]:
    """Return all possible subsets (the power set) of nums."""
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int) -> None:
        result.append(path[:])  # record current path as a valid subset
        for i in range(start, len(nums)):
            path.append(nums[i])       # choose
            backtrack(i + 1)           # explore
            path.pop()                 # un-choose

    backtrack(0)
    return result


if __name__ == "__main__":
    def normalize(subs):
        return sorted(sorted(s) for s in subs)

    assert normalize(subsets([1, 2, 3])) == normalize(
        [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
    )
    assert normalize(subsets([])) == [[]]  # edge case: empty input has only empty subset
    assert normalize(subsets([0])) == normalize([[], [0]])  # single element, value 0
    assert len(subsets([1, 2, 3, 4, 5])) == 32  # 2^5, checks count for larger input
    print("All tests passed.")
