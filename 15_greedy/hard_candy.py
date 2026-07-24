"""
Problem: Candy (LeetCode #135, Hard)

Description:
There are n children standing in a line, each assigned a rating value in
the array ratings. You must distribute candies to these children satisfying
two rules: each child gets at least one candy, and any child with a higher
rating than an immediate neighbor must receive more candies than that
neighbor. Return the minimum number of candies you need to distribute. For
example, ratings = [1, 0, 2] -> 5 (candies [2, 1, 2]); ratings = [1, 2, 2]
-> 4 (candies [1, 2, 1], the two equal-rating neighbors need no strict
inequality between them).

Approach:
Use a two-pass greedy. Initialize every child with 1 candy (satisfies the
"at least one" rule). Left-to-right pass: if ratings[i] > ratings[i-1],
this child must have more candy than the left neighbor, so set
candies[i] = candies[i-1] + 1 — this enforces the left-neighbor constraint
for every position. Right-to-left pass: if ratings[i] > ratings[i+1], this
child must also have more candy than the right neighbor, so set
candies[i] = max(candies[i], candies[i+1] + 1) — taking the max preserves
whatever the left pass already guaranteed while also satisfying the right
constraint. Doing both constraints in one combined pass is unsound (fixing
one direction can silently break the other), which is why two separate
directional passes combined with max are required; this is a subtler
greedy than a single scan because it needs the exchange argument that
"satisfy each directional constraint independently, then take the
element-wise max" yields the true minimum.

Time Complexity: O(n) — two linear passes over the ratings array.
Space Complexity: O(n) — one candies array of the same length as ratings.
"""

from typing import List, Optional


def candy(ratings: List[int]) -> int:
    """Return the minimum total candies needed to satisfy the rating constraints."""
    n = len(ratings)
    if n == 0:
        return 0
    candies = [1] * n

    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1

    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)

    return sum(candies)


if __name__ == "__main__":
    assert candy([1, 0, 2]) == 5
    assert candy([1, 2, 2]) == 4
    assert candy([]) == 0  # edge case: no children
    assert candy([5]) == 1  # edge case: single child needs exactly one candy
    assert candy([1, 2, 3, 4, 5]) == 15  # strictly increasing: 1+2+3+4+5
    assert candy([5, 4, 3, 2, 1]) == 15  # strictly decreasing, mirrors increasing case
    assert candy([1, 3, 2, 2, 1]) == 7  # tricky peak/flat/valley: candies end up [1,2,1,2,1]
    print("All tests passed.")
