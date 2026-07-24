# Hashing (Hash Maps / Sets)

## Overview
A hash map (dictionary) stores key-value pairs and, via a hash function that maps keys to array buckets, gives average O(1) insertion, lookup, and deletion regardless of how many entries it holds. A hash set is the same idea without values — just O(1) average membership testing. In Python these are `dict` and `set`, both built on the same underlying hash table implementation.

The core intuition for interviews is trading space for time: instead of re-scanning an array to check "have I seen this value/complement/prefix-sum before?", you record what's been seen in a hash structure as you go, so each new element can be checked against everything before it in O(1) instead of O(n). This turns many O(n²) brute-force pair/subarray problems into O(n) single passes.

Hashing questions are common in interviews because the pattern — "use a map to remember something so you don't have to look back" — generalizes across arrays, strings, and graphs, and testing it reveals whether a candidate defaults to nested loops or recognizes when a single pass with auxiliary memory suffices.

## When to Use
- You need O(1) average lookup, insertion, or duplicate detection.
- Phrases like "have you seen", "count of", "complement", "frequency", or "subarray sum equals".
- The brute-force solution is checking every pair or every prefix in O(n^2), and each check only needs a "have I seen X before" answer.
- You need to group or bucket items by some computed key (e.g., anagram signature, remainder mod k).

## Key Techniques
- Complement lookup: for each element, check whether `target - element` (or similar) has already been seen.
- Running prefix sum + hash map of prefix-sum frequencies, to count subarrays matching a sum condition in O(n).
- `collections.Counter` for frequency counting and comparison.
- Cycle/index-marking via hashing (or in-place index marking) to detect missing/duplicate values in O(1) space when allowed to mutate the input.
- Using a set for O(1) membership tests to avoid an O(n) linear scan for "contains".

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Insert / lookup / delete (avg) | O(1) | O(1) per entry | Hash function distributes keys across buckets evenly |
| Insert / lookup / delete (worst case) | O(n) | O(1) per entry | All keys collide into one bucket (rare with good hashing) |
| Build a frequency/prefix-sum map | O(n) | O(n) | One entry per distinct key/prefix encountered |
| Set membership test | O(1) avg | O(1) | Same hashing guarantees as a map, no value stored |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Two Sum | #1 | [easy_two_sum.py](easy_two_sum.py) |
| Medium | Subarray Sum Equals K | #560 | [medium_subarray_sum_equals_k.py](medium_subarray_sum_equals_k.py) |
| Hard | First Missing Positive | #41 | [hard_first_missing_positive.py](hard_first_missing_positive.py) |
