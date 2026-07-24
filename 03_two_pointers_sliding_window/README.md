# Two Pointers & Sliding Window

## Overview
Two pointers and sliding windows are techniques for scanning a linear structure (array or string) using one or two indices that move according to problem-specific rules, instead of nested loops. Two pointers typically start at opposite ends (or one behind the other) and move toward each other or in lockstep based on a comparison; a sliding window maintains a contiguous range `[left, right]` that expands and contracts to satisfy some constraint (a target sum, a character-count limit, "no duplicates").

The core intuition is monotonicity: as one pointer advances, some quantity (sum, distinct-character count, window validity) changes predictably, so we never need to re-examine work already done. That's what turns an O(n²) brute-force scan of all subarrays/pairs into an O(n) or O(n log n) single pass.

Interviewers favor these problems because they test whether a candidate can identify and exploit monotonic structure — recognizing when shrinking or growing a window (or moving a pointer) is always safe — rather than defaulting to brute force.

## When to Use
- The input is a sorted array and you need to find a pair/triplet matching a target.
- Phrases like "contiguous subarray/substring", "longest/shortest window", "at most K distinct", or "no repeating characters".
- You need to shrink or grow a range based on a running condition (sum, count, character frequency).
- A brute-force solution would check all O(n²) subarrays/substrings but the answer only needs each element to be added/removed from a window once.

## Key Techniques
- Opposite-direction two pointers on sorted arrays (converge based on comparing the sum/product to a target).
- Fast/slow pointers for cycle detection or in-place array compaction.
- Expanding/contracting sliding window with a hash map or array tracking counts inside the window.
- Shrink-while-invalid loop: grow the window by moving `right`, then shrink from `left` while a constraint is violated.
- Tracking the "best" window size/content whenever the window becomes valid.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Two-pointer scan (sorted array) | O(n) | O(1) | Each pointer moves at most n steps total |
| Sliding window (single pass) | O(n) | O(k) | Each index enters/leaves window once; k = window alphabet/key size |
| Fixed-size window | O(n) | O(k) | Window slides by one each step, O(1) update per step |
| Shrinking window with hash map | O(n) | O(k) | Amortized O(1) per character add/remove |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Two Sum II - Input Array Is Sorted | #167 | [easy_two_sum_ii_input_array_is_sorted.py](easy_two_sum_ii_input_array_is_sorted.py) |
| Medium | Longest Substring Without Repeating Characters | #3 | [medium_longest_substring_without_repeating_characters.py](medium_longest_substring_without_repeating_characters.py) |
| Hard | Minimum Window Substring | #76 | [hard_minimum_window_substring.py](hard_minimum_window_substring.py) |
