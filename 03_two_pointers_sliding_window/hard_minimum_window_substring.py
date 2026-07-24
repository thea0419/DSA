"""
Problem: Minimum Window Substring (LeetCode #76, Hard)

Description:
Given two strings `s` and `t`, return the minimum window substring of `s`
such that every character in `t` (including duplicates) is included in the
window. If no such substring exists, return the empty string "".
Example: s = "ADOBECODEBANC", t = "ABC" -> "BANC", the shortest substring of
s that contains 'A', 'B', and 'C'.

Approach:
Use a sliding window with two pointers. First build a frequency map of the
characters required by `t`. Expand the window by moving `right`, decrementing
the required count for each character consumed, and track how many distinct
required characters have had their count fully satisfied. Once the window
contains everything required, greedily shrink it from `left` to find the
smallest valid window ending near `right`, restoring counts as characters
leave the window. Record the best (smallest) valid window seen throughout.
This achieves O(n) because each character is added by `right` once and
removed by `left` at most once, versus the brute-force check of every
substring for validity, which is O(n^2) or worse.

Time Complexity: O(n + m) — n = len(s) for the two-pointer scan, m = len(t)
to build the initial frequency map.
Space Complexity: O(k) — k = number of distinct characters in t, for the
frequency map (bounded by a small constant alphabet in practice).
"""

from collections import Counter


def min_window(s: str, t: str) -> str:
    """Return the smallest substring of s containing all characters of t."""
    if not s or not t:
        return ""

    required = Counter(t)
    missing = len(required)  # count of distinct chars not yet fully satisfied
    window_counts = {}

    best_len = float("inf")
    best_left = 0
    left = 0

    for right, ch in enumerate(s):
        window_counts[ch] = window_counts.get(ch, 0) + 1
        if ch in required and window_counts[ch] == required[ch]:
            missing -= 1

        # Shrink the window from the left while it's still fully valid.
        while missing == 0:
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_left = left

            left_ch = s[left]
            window_counts[left_ch] -= 1
            if left_ch in required and window_counts[left_ch] < required[left_ch]:
                missing += 1
            left += 1

    return "" if best_len == float("inf") else s[best_left:best_left + best_len]


if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"  # edge case: single matching char
    assert min_window("a", "aa") == ""  # edge case: t needs more than s has
    assert min_window("", "a") == ""  # edge case: empty s
    assert min_window("a", "") == ""  # edge case: empty t
    assert min_window("ab", "b") == "b"
    assert min_window("aa", "aa") == "aa"  # tricky: duplicate chars required
    print("All tests passed.")
