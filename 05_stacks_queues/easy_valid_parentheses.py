"""
Problem: Valid Parentheses (LeetCode #20, Easy)

Description:
Given a string `s` containing just the characters '(', ')', '{', '}', '[',
and ']', determine if the input string is valid. A string is valid if
brackets close in the correct order and every opening bracket has a
matching closing bracket of the same type.
Example: s = "()[]{}" -> True. s = "(]" -> False.

Approach:
Use a stack to track unmatched opening brackets. Scan the string once: push
opening brackets onto the stack, and on a closing bracket, check that the
stack is non-empty and its top matches the expected opening bracket for
this closer (using a map from closer to opener); if not, the string is
invalid. At the end, the string is valid only if the stack is empty (no
unmatched openers remain). This works because a stack naturally captures
"most recently opened, must be closed first" — the LIFO order required by
nested brackets.

Time Complexity: O(n) — one pass through the string, each char pushed/popped
at most once.
Space Complexity: O(n) — worst case the stack holds every character (all
openers).
"""


def is_valid(s: str) -> bool:
    """Return True if the brackets in s are validly matched and nested."""
    closer_to_opener = {")": "(", "]": "[", "}": "{"}
    stack = []

    for ch in s:
        if ch in closer_to_opener:
            if not stack or stack[-1] != closer_to_opener[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)

    return not stack


if __name__ == "__main__":
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False  # wrong nesting order
    assert is_valid("{[]}") is True  # properly nested
    assert is_valid("") is True  # edge case: empty string
    assert is_valid("(") is False  # edge case: unmatched opener
    assert is_valid(")") is False  # edge case: unmatched closer with empty stack
    assert is_valid("((()))") is True  # deep nesting, single type
    print("All tests passed.")
