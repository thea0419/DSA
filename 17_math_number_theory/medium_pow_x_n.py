"""
Problem: Pow(x, n) (LeetCode #50, Medium)

Description:
Implement pow(x, n), which calculates x raised to the power n (i.e. x^n),
without using a built-in power function. n can be negative, in which case
x^n = 1 / x^(-n). For example, x = 2.0, n = 10 -> 1024.0;
x = 2.0, n = -2 -> 0.25 (1 / 2^2).

Approach:
A naive approach multiplies x by itself n times, costing O(n). Instead use
fast exponentiation ("exponentiation by squaring"): x^n = (x^(n//2))^2 when
n is even, and x^n = x * (x^(n//2))^2 when n is odd (integer division
truncates). Recursively halving n gives O(log n) multiplications instead of
O(n). For negative n, compute the result for the positive exponent -n and
take the reciprocal at the end, being careful that negating the smallest
representable negative int (like the classic INT_MIN case) doesn't overflow
in languages with fixed-width integers — Python ints don't overflow, but we
still convert n to its absolute value in a way that's safe and idiomatic.

Time Complexity: O(log n) — the exponent is halved at each recursive step.
Space Complexity: O(log n) — recursion depth (O(1) if converted to an iterative loop).
"""

from typing import List, Optional


def my_pow(x: float, n: int) -> float:
    """Compute x raised to the integer power n using fast exponentiation."""

    def fast_pow(base: float, exp: int) -> float:
        # exp is always >= 0 here
        if exp == 0:
            return 1.0
        half = fast_pow(base, exp // 2)
        if exp % 2 == 0:
            return half * half
        return half * half * base

    if n < 0:
        return 1.0 / fast_pow(x, -n)
    return fast_pow(x, n)


if __name__ == "__main__":
    assert my_pow(2.0, 10) == 1024.0
    assert abs(my_pow(2.1, 3) - 9.261) < 1e-9
    assert my_pow(2.0, -2) == 0.25
    assert my_pow(2.0, 0) == 1.0  # edge case: exponent zero
    assert my_pow(0.0, 5) == 0.0  # edge case: base zero, positive exponent
    assert my_pow(1.0, 999999) == 1.0  # tricky: large exponent but base is 1
    assert my_pow(-2.0, 3) == -8.0  # negative base with odd exponent
    assert my_pow(-2.0, 2) == 4.0  # negative base with even exponent
    print("All tests passed.")
