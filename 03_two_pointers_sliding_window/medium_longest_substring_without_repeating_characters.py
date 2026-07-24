"""
Problem: Longest Substring Without Repeating Characters (LeetCode #3, Medium)

Description:
Given a string `s`, find the length of the longest substring without
repeating characters. Example: s = "abcabcbb" -> 3, because the longest
substring without repeats is "abc". s = "bbbbb" -> 1 ("b").

Approach:
Maintain a sliding window `[left, right]` that always contains only unique
characters, tracked via a hash map from character to its most recent index.
Expand the window by moving `right` forward one character at a time. If the
new character was already seen at an index inside the current window, jump
`left` to just past that previous occurrence (never move it backward,
otherwise dupes could be reintroduced). At each step, update the best
length seen using the current window size. This avoids the brute-force
approach of checking every substring for uniqueness in O(n^3) (or O(n^2)
with a set), collapsing it to a single O(n) pass.

Time Complexity: O(n) — each character is visited by `right` once and
`left` moves forward monotonically, never revisiting.
Space Complexity: O(min(n, k)) — the hash map holds at most one entry per
distinct character, bounded by the input length or alphabet size k.
"""


def length_of_longest_substring(s: str) -> int:
    """Return the length of the longest substring of s with no repeats."""
    last_seen_index = {}  # char -> most recent index seen
    left = 0
    best_length = 0

    for right, ch in enumerate(s):
        if ch in last_seen_index and last_seen_index[ch] >= left:
            left = last_seen_index[ch] + 1
        last_seen_index[ch] = right
        best_length = max(best_length, right - left + 1)

    return best_length


if __name__ == "__main__":
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3  # "wke"
    assert length_of_longest_substring("") == 0  # edge case: empty string
    assert length_of_longest_substring(" ") == 1  # edge case: single space
    assert length_of_longest_substring("abba") == 2  # tricky: repeat jump-back
    assert length_of_longest_substring("dvdf") == 3  # tricky: overlapping repeat
    print("All tests passed.")
