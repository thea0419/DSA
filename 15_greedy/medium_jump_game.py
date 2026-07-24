"""
Problem: Jump Game (LeetCode #55, Medium)

Description:
You are given an integer array nums. You start at index 0. Each element
nums[i] represents the maximum jump length from that position. Return True
if you can reach the last index, False otherwise. For example,
nums = [2, 3, 1, 1, 4] -> True (jump 1 step from index 0 to 1, then 3 steps
to the last index). nums = [3, 2, 1, 0, 4] -> False (you get stuck at
index 3, which has value 0, before ever reaching index 4).

Approach:
Track the farthest index reachable so far while scanning left to right. At
each index i, if i is beyond the current farthest reach, the position is
unreachable and we can stop early returning False. Otherwise update
farthest = max(farthest, i + nums[i]). If farthest ever reaches or exceeds
the last index, return True immediately. This greedy scan works because
the only thing that matters for future reachability is the single number
"farthest index reachable" — we never need to remember exactly which
earlier index produced that reach, so no backtracking or DP table is
needed, unlike a naive DP that would compute reachability per index in
O(n^2).

Time Complexity: O(n) — single left-to-right pass.
Space Complexity: O(1) — only a running farthest-reach variable.
"""

from typing import List, Optional


def can_jump(nums: List[int]) -> bool:
    """Return True if the last index is reachable starting from index 0."""
    farthest = 0
    last_index = len(nums) - 1
    for i, jump in enumerate(nums):
        if i > farthest:
            return False  # this index is unreachable; stuck before getting here
        farthest = max(farthest, i + jump)
        if farthest >= last_index:
            return True
    return farthest >= last_index


if __name__ == "__main__":
    assert can_jump([2, 3, 1, 1, 4]) is True
    assert can_jump([3, 2, 1, 0, 4]) is False
    assert can_jump([0]) is True  # edge case: already at the last index
    assert can_jump([1, 0, 1, 0]) is False  # tricky: stuck at index 1 with a zero
    assert can_jump([2, 0, 0]) is True  # jump straight over the zeros from index 0
    print("All tests passed.")
