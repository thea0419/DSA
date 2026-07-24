# Strings

## Overview
Strings are sequences of characters and, for interview purposes, behave like read-only arrays with extra semantics: character encoding, case sensitivity, and comparison rules. Many string problems are really array problems in disguise (two pointers, sliding windows, hashing) with the added twist of needing a character-frequency map or a way to normalize/compare substrings.

The core intuition interviewers look for is whether a candidate can manipulate text efficiently without falling back on repeated substring slicing (which is O(n) per slice in Python and quietly turns an O(n) algorithm into O(n²)). Strong string solutions lean on character-count arrays/dictionaries, two-pointer scans, and stacks for nested/bracketed structure (like expression parsing).

Strings show up constantly in interviews because they map directly to real-world text processing tasks — parsing, validation, tokenization — and because subtle edge cases (empty string, unicode, whitespace, case folding) reveal how careful a candidate is.

## When to Use
- The input is text and the problem asks about anagrams, palindromes, substrings, or character frequency.
- Phrases like "ignoring case", "alphanumeric only", "valid expression", "group by", or "longest substring".
- You need to compare strings for equivalence under some transformation (sorted characters, character counts).
- The problem involves parsing nested structure (parentheses, operators) from a string.

## Key Techniques
- Two-pointer scans from both ends (palindrome checks) or one direction (sliding window).
- Character frequency maps (`collections.Counter` or fixed-size arrays for lowercase/ASCII) as anagram/signature keys.
- Sorting a string's characters to produce a canonical form for grouping.
- Stack-based parsing for nested expressions, including maintaining a running result/sign across parentheses.
- Normalizing input first (lowercasing, filtering non-alphanumeric) before applying the core algorithm.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Single pass scan | O(n) | O(1) | Visit each character once |
| Build frequency map | O(n) | O(k) | k = size of the character alphabet |
| Sort characters (canonical form) | O(n log n) | O(n) | Comparison sort of the character list |
| Stack-based parsing | O(n) | O(n) | Each character pushed/popped at most once |
| Two-pointer palindrome check | O(n) | O(1) | Pointers meet in the middle in one pass |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Valid Palindrome | #125 | [easy_valid_palindrome.py](easy_valid_palindrome.py) |
| Medium | Group Anagrams | #49 | [medium_group_anagrams.py](medium_group_anagrams.py) |
| Hard | Basic Calculator | #224 | [hard_basic_calculator.py](hard_basic_calculator.py) |
