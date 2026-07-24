"""
Problem: Valid Palindrome (LeetCode #125, Easy)

Description:
Given a string `s`, determine if it is a palindrome after converting all
uppercase letters to lowercase and removing all non-alphanumeric characters.
An empty string (after filtering) reads as a valid palindrome.
Example: s = "A man, a plan, a canal: Panama" -> True, because filtering and
lowercasing yields "amanaplanacanalpanama", which reads the same forwards
and backwards.

Approach:
Use two pointers, one starting at the beginning and one at the end of the
string. Advance each pointer inward past any character that isn't
alphanumeric, then compare the lowercased characters at both pointers. If
they ever differ, the string is not a palindrome; if the pointers cross
without a mismatch, it is. This does the filtering and comparison in a
single pass without allocating a cleaned copy of the string, unlike the
brute-force approach of building a filtered string and comparing it to its
reverse (which uses O(n) extra space for the copy).

Time Complexity: O(n) — each pointer traverses at most the length of the
string once.
Space Complexity: O(1) — only two index pointers are used, no extra copy.
"""


def is_palindrome(s: str) -> bool:
    """Return True if s is a palindrome, ignoring case and non-alphanumerics."""
    left, right = 0, len(s) - 1

    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1

        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True  # edge case: only whitespace filters to empty
    assert is_palindrome("") is True  # edge case: empty string
    assert is_palindrome("0P") is False  # digit vs letter, tricky adversarial case
    assert is_palindrome(".,") is True  # only punctuation filters to empty
    assert is_palindrome("Was it a car or a cat I saw?") is True
    print("All tests passed.")
