"""
Problem: Combination Sum (LeetCode #39, Medium)

Description:
Given an array of distinct positive integers candidates and a target
integer target, return all unique combinations of candidates where the
chosen numbers sum to target. The same number may be chosen from candidates
an unlimited number of times. Combinations are considered unique by the
multiset of numbers chosen (order does not matter). For example,
candidates = [2, 3, 6, 7], target = 7 -> [[2, 2, 3], [7]].

Approach:
Backtrack while tracking the remaining target. At each step, try each
candidate from the current start index onward (never going backward, which
prevents duplicate combinations like [2,3] and [3,2] both appearing). Since
a candidate can be reused, the recursive call keeps the same start index i
(not i+1) when descending. Prune a branch immediately once the remaining
target goes below zero, or once candidates[i] alone exceeds what's left
(fast if candidates are sorted first). When remaining target hits exactly
zero, record the current path. This is more efficient than pure brute
force because pruning cuts off entire subtrees once the running sum
exceeds target.

Time Complexity: O(2^target) worst case — bounded by the number of valid
combination paths explored; sorting candidates first is O(k log k).
Space Complexity: O(target / min(candidates)) — max recursion depth, excluding output.
"""

from typing import List, Optional


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """Return all unique combinations of candidates (with repetition) summing to target."""
    candidates.sort()
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break  # sorted, so no further candidate can fit either
            path.append(c)
            backtrack(i, remaining - c)  # reuse allowed: stay at index i
            path.pop()

    backtrack(0, target)
    return result


if __name__ == "__main__":
    def normalize(combos):
        return sorted(sorted(c) for c in combos)

    assert normalize(combination_sum([2, 3, 6, 7], 7)) == normalize([[2, 2, 3], [7]])
    assert normalize(combination_sum([2, 3, 5], 8)) == normalize(
        [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    )
    assert combination_sum([2], 1) == []  # edge case: no combination possible
    assert normalize(combination_sum([1], 2)) == [[1, 1]]  # repetition of single candidate
    assert normalize(combination_sum([1], 1)) == [[1]]  # minimal exact match
    print("All tests passed.")
