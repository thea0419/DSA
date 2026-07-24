"""
Problem: Coin Change (LeetCode #322, Medium)

Description:
You are given an integer array coins representing coin denominations and an
integer amount representing a target sum. Return the fewest number of coins
needed to make up that amount using any number of each coin. If the amount
cannot be made up by any combination of the coins, return -1. For example,
coins = [1, 2, 5], amount = 11 -> 3 (5 + 5 + 1).

Approach:
This is an unbounded knapsack-style DP. Let dp[a] be the minimum number of
coins needed to make amount a. Base case dp[0] = 0. For every amount a from
1 to amount, dp[a] = min(dp[a - c] + 1) over every coin c <= a, since using
coin c means we need one more coin than however many were needed for the
remaining amount a - c. We initialize dp with infinity to represent
"unreachable" and fill it bottom-up; if dp[amount] is still infinity at the
end, no combination works. The naive brute-force approach explores every
combination of coins recursively, which is exponential; the DP table
collapses this to reusing already-solved sub-amounts.

Time Complexity: O(amount * len(coins)) — for each amount we try every coin.
Space Complexity: O(amount) — one DP array indexed by amount.
"""

from typing import List, Optional


def coin_change(coins: List[int], amount: int) -> int:
    """Return the fewest coins needed to make amount, or -1 if impossible."""
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != INF else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3  # 5 + 5 + 1
    assert coin_change([2], 3) == -1  # impossible with only even coin
    assert coin_change([1], 0) == 0  # edge case: zero amount needs zero coins
    assert coin_change([1], 2) == 2  # 1 + 1
    assert coin_change([1, 3, 4, 5], 7) == 2  # 3 + 4, tricky: greedy 5+1+1 would be worse
    assert coin_change([186, 419, 83, 408], 6249) == 20  # larger adversarial case
    print("All tests passed.")
