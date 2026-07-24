"""
Problem: Palindrome Number (LeetCode #9, Easy)

Description:
Given an integer x, return True if x is a palindrome integer (reads the
same forward and backward), and False otherwise. Negative numbers are
never palindromes because of the leading minus sign. For example, x = 121
-> True; x = -121 -> False (reads "121-" backward); x = 10 -> False
(reads "01" backward, which isn't the same as "10").

Approach:
Avoid converting to a string (the follow-up constraint on this problem) by
reversing only half of the number using arithmetic and comparing it to the
remaining half. Negative numbers and numbers ending in 0 (except 0 itself)
can be rejected immediately: a non-zero number ending in 0 would need to
start with 0 to be a palindrome, which is impossible for a normal integer
literal. Otherwise, repeatedly peel off the last digit of x with x % 10,
build it into a reversed_half accumulator, and shrink x with integer
division by 10, stopping once x <= reversed_half (meaning we've processed
at least half the digits). For even digit counts, x == reversed_half; for
odd digit counts, the middle digit is duplicated in reversed_half, so we
discard it by integer-dividing reversed_half by 10 before comparing.

Time Complexity: O(log10(x)) — proportional to the number of digits, halved.
Space Complexity: O(1) — only a few integer accumulators.
"""

from typing import List, Optional


def is_palindrome(x: int) -> bool:
    """Return True if x reads the same forwards and backwards as a base-10 integer."""
    if x < 0 or (x % 10 == 0 and x != 0):
        return False

    reversed_half = 0
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10

    # even digit count: x == reversed_half
    # odd digit count: middle digit is in reversed_half's last digit, drop it
    return x == reversed_half or x == reversed_half // 10


if __name__ == "__main__":
    assert is_palindrome(121) is True
    assert is_palindrome(-121) is False
    assert is_palindrome(10) is False
    assert is_palindrome(0) is True  # edge case: single digit zero
    assert is_palindrome(1) is True  # edge case: single digit non-zero
    assert is_palindrome(12321) is True  # odd number of digits, true middle
    assert is_palindrome(123321) is True  # even number of digits
    assert is_palindrome(1000021) is False  # tricky: close to palindrome but not quite
    print("All tests passed.")
