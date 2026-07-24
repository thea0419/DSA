"""
Problem: Climbing Stairs (LeetCode #70, Easy)

Description:
You are climbing a staircase that takes n steps to reach the top. Each time
you can climb either 1 or 2 steps. Return the number of distinct ways you
can climb to the top. For example, with n = 3, the distinct ways are
[1,1,1], [1,2], [2,1], giving 3 ways total.

Approach:
Let dp[i] be the number of distinct ways to reach step i. To reach step i,
the last move was either a single step from i-1 or a double step from i-2,
so dp[i] = dp[i-1] + dp[i-2]. This is exactly the Fibonacci recurrence with
base cases dp[0] = 1 (one way to "reach" the ground: do nothing) and
dp[1] = 1. A brute-force recursive solution without memoization would branch
into 2 choices at every step, giving O(2^n) time; caching or iterating
collapses this to linear time. Since each state only depends on the two
previous states, we can iterate with two rolling variables instead of a
full array.

Time Complexity: O(n) — one pass computing each state once.
Space Complexity: O(1) — only two rolling variables are kept.
"""

from typing import List, Optional


def climb_stairs(n: int) -> int:
    """Return the number of distinct ways to climb n stairs taking 1 or 2 steps at a time."""
    if n <= 1:
        return 1
    prev2, prev1 = 1, 1  # ways to reach step 0, step 1
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(0) == 1  # edge case: no steps needed
    assert climb_stairs(10) == 89  # larger case, verifies Fibonacci growth
    print("All tests passed.")
