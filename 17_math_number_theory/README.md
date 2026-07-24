# Math & Number Theory

## Overview
Math and number theory problems ask you to reason directly about numbers — their digits, magnitudes, divisibility, or algebraic structure — rather than about a data structure holding them. Unlike most DSA topics, there is no single unifying data structure; the unifying skill is translating a numeric or linguistic rule into precise, edge-case-safe arithmetic and control flow.

Common sub-patterns include digit manipulation (reversing, extracting, comparing digits without converting to a string), fast exponentiation via repeated squaring, and structured number-to-text conversion by decomposing a number into fixed-size groups (e.g. thousands, millions) and mapping each group through a small set of word tables.

Interviewers ask these questions to see whether a candidate handles overflow, negative numbers, and off-by-one boundaries carefully, and whether they can decompose a seemingly ad-hoc problem (like "spell out this number") into a small number of reusable helper rules.

## When to Use
- The problem is fundamentally about a number's structure: digits, powers, divisors, primality.
- You are asked to avoid converting to a string, or explicitly to solve "without using library functions" (e.g. no `pow`, no `str()`).
- The problem needs a mapping between numeric magnitude and a fixed vocabulary (like spelling out numbers in English).
- Recursive halving cuts the problem size logarithmically (e.g. computing a power).

## Key Techniques
- Digit-by-digit processing via repeated `% 10` and `// 10`.
- Fast exponentiation by squaring: `x^n = (x^(n//2))^2`, halved into `x^(n/2) * x^(n/2)`.
- Careful handling of negative exponents/numbers (e.g. `x^-n = 1 / x^n`, watch for the `INT_MIN` overflow edge case).
- Grouping digits into chunks of three (hundreds/thousands/millions) with a lookup table for word conversion.
- Reversing a number/checking palindromes via arithmetic instead of string reversal, to save space.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Digit-by-digit reversal / palindrome check | O(log n) | O(1) | Number of digits is proportional to log of the value |
| Fast exponentiation (x^n) | O(log n) | O(log n) recursive / O(1) iterative | Halves the exponent each step |
| Integer to English words | O(log n) | O(log n) | Proportional to number of 3-digit groups in the number |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Palindrome Number | #9 | [easy_palindrome_number.py](easy_palindrome_number.py) |
| Medium | Pow(x, n) | #50 | [medium_pow_x_n.py](medium_pow_x_n.py) |
| Hard | Integer to English Words | #273 | [hard_integer_to_english_words.py](hard_integer_to_english_words.py) |
