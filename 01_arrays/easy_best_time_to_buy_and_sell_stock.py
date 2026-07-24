"""
Problem: Best Time to Buy and Sell Stock (LeetCode #121, Easy)

Description:
You are given an array `prices` where `prices[i]` is the price of a given
stock on day `i`. You want to maximize your profit by choosing a single day
to buy one stock and a different later day to sell that stock. Return the
maximum profit you can achieve from this transaction. If no profit is
possible, return 0.
Example: prices = [7,1,5,3,6,4] -> buy on day 2 (price 1), sell on day 5
(price 6), profit = 5.

Approach:
Scan the array once while tracking the minimum price seen so far. At each
day, compute the profit if we sold today (current price - min price seen so
far) and keep the running maximum of that profit. This works because the
best sell day for a fixed buy day is irrelevant — we only need to know, for
each day, the cheapest possible buy day before it. A brute-force approach
would check every (buy, sell) pair in O(n^2); tracking a running minimum
collapses this to a single O(n) pass.

Time Complexity: O(n) — one pass through the prices array.
Space Complexity: O(1) — only two running variables are kept.
"""

from typing import List


def max_profit(prices: List[int]) -> int:
    """Return the maximum profit from one buy-sell transaction."""
    if not prices:
        return 0

    min_price_so_far = prices[0]
    best_profit = 0

    for price in prices[1:]:
        best_profit = max(best_profit, price - min_price_so_far)
        min_price_so_far = min(min_price_so_far, price)

    return best_profit


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0  # prices only fall, no profit
    assert max_profit([]) == 0  # edge case: empty input
    assert max_profit([5]) == 0  # edge case: single day, can't transact
    assert max_profit([2, 4, 1, 7]) == 6  # buy at 1 (idx 2), sell at 7 (idx 3)
    assert max_profit([3, 3, 3, 3]) == 0  # flat prices, no profit possible
    print("All tests passed.")
