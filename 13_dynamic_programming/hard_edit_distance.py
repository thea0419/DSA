"""
Problem: Edit Distance (LeetCode #72, Hard)

Description:
Given two strings word1 and word2, return the minimum number of operations
required to convert word1 to word2. You have three operations available:
insert a character, delete a character, or replace a character. For
example, word1 = "horse", word2 = "ros" -> 3 (horse -> rorse -> rose -> ros).

Approach:
Define dp[i][j] as the edit distance between word1[:i] and word2[:j]. Base
cases: dp[0][j] = j (insert j characters) and dp[i][0] = i (delete i
characters). For the general transition, if word1[i-1] == word2[j-1] the
characters already match, so dp[i][j] = dp[i-1][j-1] (no operation needed).
Otherwise we take the best of three choices: replace (dp[i-1][j-1] + 1),
delete from word1 (dp[i-1][j] + 1), or insert into word1 (dp[i][j-1] + 1).
This is a classic 2D grid DP; brute-force recursion without memoization
re-explores the same (i, j) prefixes exponentially many times, whereas the
table fills each cell once from three neighbors already computed.

Time Complexity: O(m * n) — one cell computed per pair of prefix lengths.
Space Complexity: O(m * n) — full 2D table (reducible to O(min(m, n)) with row rolling).
"""

from typing import List, Optional


def min_distance(word1: str, word2: str) -> int:
    """Return the minimum edit distance (insert/delete/replace) between word1 and word2."""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j - 1],  # replace
                    dp[i - 1][j],      # delete from word1
                    dp[i][j - 1],      # insert into word1
                )
    return dp[m][n]


if __name__ == "__main__":
    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "") == 0  # edge case: both empty
    assert min_distance("", "abc") == 3  # edge case: one empty, pure insertions
    assert min_distance("abc", "") == 3  # edge case: pure deletions
    assert min_distance("a", "a") == 0  # identical strings
    assert min_distance("abcdef", "azced") == 3  # tricky mixed operations
    print("All tests passed.")
