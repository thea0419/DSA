# Bit Manipulation

## Overview
Bit manipulation problems exploit the binary representation of integers to solve tasks with clever, low-level operations — XOR, AND, OR, shifts, and masks — instead of higher-level data structures. Because CPU bitwise operations are O(1) per operation, solutions built on them are often dramatically faster and more memory-efficient than the "obvious" approach.

The core intuition is knowing what each operator is good for: XOR cancels identical values and is commutative/associative (useful for "find the odd one out"), AND/OR/shift combinations let you isolate, set, clear, or test individual bits, and building numbers bit-by-bit (e.g. via a trie over bits) lets you reason about prefixes of a binary representation the same way a string trie reasons about prefixes of characters.

Interviewers ask these problems to test comfort with low-level representations and the ability to translate a numeric/combinatorial problem into a bit-level trick — a skill valued for performance-sensitive code and for demonstrating first-principles thinking beyond memorized templates.

Note: Maximum XOR of Two Numbers in an Array (#421) is officially labeled Medium on LeetCode; it is used here as our "hard" slot because a trie-over-bits approach is the most advanced commonly-asked bit-manipulation technique.

## When to Use
- The problem mentions "appears once", "appears twice", "duplicate" alongside array values — often an XOR trick.
- You need to count set bits, or compute bit-counts for a whole range of numbers efficiently.
- The problem involves maximizing/minimizing an XOR, AND, or OR across pairs — often solved with a trie over bit representations or greedy bit-by-bit construction.
- Keywords like "without extra space", "in O(1) space", "using bitwise operators only".

## Key Techniques
- XOR self-cancellation: `x ^ x == 0` and `x ^ 0 == x`, useful for finding unmatched elements.
- `n & (n - 1)` clears the lowest set bit — useful for counting set bits or checking powers of two.
- Building a DP table for bit counts using `bits[i] = bits[i >> 1] + (i & 1)`.
- Bitwise trie (binary trie) where each node branches on 0/1 for a specific bit position, enabling greedy "pick the opposite bit if available" maximization.
- Bit masking to isolate (`x & mask`), set (`x | mask`), or clear (`x & ~mask`) specific bits.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| XOR scan to find unique element | O(n) | O(1) | One pass XOR-ing all elements together |
| Counting bits for 0..n | O(n) | O(n) | Each count reuses a previously computed smaller count |
| Max XOR via bitwise trie | O(n * b) | O(n * b) | Insert n numbers of b bits each, then query each against the trie |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Single Number | #136 | [easy_single_number.py](easy_single_number.py) |
| Medium | Counting Bits | #338 | [medium_counting_bits.py](medium_counting_bits.py) |
| Hard | Maximum XOR of Two Numbers in an Array | #421 | [hard_maximum_xor.py](hard_maximum_xor.py) |
