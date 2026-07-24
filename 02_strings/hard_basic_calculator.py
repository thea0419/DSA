"""
Problem: Basic Calculator (LeetCode #224, Hard)

Description:
Given a string `s` representing a mathematical expression containing
non-negative integers, '+', '-', '(', ')', and spaces, evaluate and return
its value. The expression is guaranteed to be valid, and there is no
multiplication or division. Example: s = "(1+(4+5+2)-3)+(6+8)" -> 23.

Approach:
Use a running `result`, a running `sign` (+1 or -1) to apply to the next
number, and a stack that saves `(result, sign)` pairs whenever we enter a
parenthesized sub-expression. Walk the string once: accumulate multi-digit
numbers, apply the current sign when a number finishes, flip/set the sign on
'+'/'-', push the current state and reset on '(', and on ')' pop the saved
sign and result and fold the completed sub-expression's value back into the
outer expression. This linear scan avoids building an AST or using `eval`
(unsafe and not O(n) guaranteed); it mirrors how a human resolves
parentheses by "remembering where they were" before descending into one.

Time Complexity: O(n) — each character is processed exactly once.
Space Complexity: O(n) — the stack can hold one (result, sign) pair per
level of nested parentheses, up to O(n) in the worst case.
"""


def calculate(s: str) -> int:
    """Evaluate a basic arithmetic expression with +, -, (, ) and spaces."""
    stack = []
    result = 0
    number = 0
    sign = 1  # +1 or -1, applied to the next completed number

    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)
        elif ch in "+-":
            result += sign * number
            number = 0
            sign = 1 if ch == "+" else -1
        elif ch == "(":
            # Save the state accumulated so far, then start fresh inside
            # the parentheses.
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif ch == ")":
            result += sign * number
            number = 0
            # Fold the sub-expression's result into the outer expression
            # using the sign that preceded this '('.
            result *= stack.pop()  # sign before '('
            result += stack.pop()  # result accumulated before '('
        # spaces are ignored

    result += sign * number
    return result


if __name__ == "__main__":
    assert calculate("1 + 1") == 2
    assert calculate(" 2-1 + 2 ") == 3
    assert calculate("(1+(4+5+2)-3)+(6+8)") == 23
    assert calculate("2-(5-6)") == 3  # nested subtraction flips sign correctly
    assert calculate("-2+ 1") == -1  # edge case: leading unary minus
    assert calculate("(7)") == 7  # edge case: single number in parens
    assert calculate("1-(-(2))") == 3  # tricky: doubly-nested negation
    print("All tests passed.")
