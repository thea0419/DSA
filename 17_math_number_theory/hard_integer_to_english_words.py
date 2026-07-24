"""
Problem: Integer to English Words (LeetCode #273, Hard)

Description:
Convert a non-negative integer num to its English words representation.
For example, num = 123 -> "One Hundred Twenty Three"; num = 1234567 ->
"One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven";
num = 0 -> "Zero". Constraints allow num up to 2^31 - 1.

Approach:
Break the number into groups of three digits (ones, thousands, millions,
billions) by repeatedly taking num % 1000 and num //= 1000. Each 3-digit
group is converted independently by a helper that handles hundreds, then
the special-cased teens (10-19, which don't follow the regular
tens-and-ones pattern), then regular tens plus ones. Groups are combined
from most significant to least significant, appending the matching scale
word ("Billion", "Million", "Thousand") only for non-zero groups, since a
zero group contributes nothing to the final phrase (e.g. 1000000 should
not become "One Million Zero Thousand"). This decomposition turns an
otherwise sprawling ad-hoc problem into three small, reusable lookup
tables plus a loop over scale groups.

Time Complexity: O(log num) — proportional to the number of 3-digit groups (constant-bounded lookups within each group).
Space Complexity: O(log num) — result word list grows with the number of groups.
"""

from typing import List, Optional

_ONES = [
    "", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine",
    "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen",
    "Seventeen", "Eighteen", "Nineteen",
]
_TENS = [
    "", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety",
]
_SCALES = [(1_000_000_000, "Billion"), (1_000_000, "Million"), (1_000, "Thousand")]


def _convert_below_thousand(num: int) -> List[str]:
    """Convert a number in [0, 999] into a list of English word tokens."""
    words: List[str] = []
    if num >= 100:
        words.append(_ONES[num // 100])
        words.append("Hundred")
        num %= 100
    if 10 <= num <= 19:
        words.append(_ONES[num])
    else:
        if num >= 20:
            words.append(_TENS[num // 10])
            num %= 10
        if num > 0:
            words.append(_ONES[num])
    return words


def number_to_words(num: int) -> str:
    """Return the English words representation of a non-negative integer."""
    if num == 0:
        return "Zero"

    words: List[str] = []
    for value, name in _SCALES:
        if num >= value:
            words.extend(_convert_below_thousand(num // value))
            words.append(name)
            num %= value
    if num > 0:
        words.extend(_convert_below_thousand(num))

    return " ".join(words)


if __name__ == "__main__":
    assert number_to_words(0) == "Zero"
    assert number_to_words(123) == "One Hundred Twenty Three"
    assert number_to_words(12345) == "Twelve Thousand Three Hundred Forty Five"
    assert (
        number_to_words(1234567)
        == "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
    )
    assert number_to_words(1000000) == "One Million"  # tricky: zero-valued middle group omitted
    assert number_to_words(10) == "Ten"  # edge case: teen-range special word
    assert number_to_words(100) == "One Hundred"  # edge case: exact hundred, no trailing words
    assert number_to_words(1000) == "One Thousand"  # edge case: exact thousand
    assert (
        number_to_words(2147483647)
        == "Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand "
        "Six Hundred Forty Seven"
    )  # LeetCode's max constraint value (2^31 - 1)
    print("All tests passed.")
