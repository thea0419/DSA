# Sorting & Searching

## Overview
Sorting arranges data into a defined order so that structure (adjacency, monotonicity) can be exploited; searching locates a target within data, and does so far more efficiently when the data is already sorted. The two are deeply linked: binary search's O(log n) performance depends entirely on the sorted-order invariant, and many "sort then search/scan" strategies turn an O(n^2) brute-force comparison into an O(n log n) solution.

The core intuition for binary search is that at each step you can discard half of the remaining search space by comparing the target to a midpoint, because sortedness guarantees which half the answer must be in. This generalizes beyond plain "find x in a sorted array" to searching over rotated arrays, answer spaces (binary search on the answer), and even conceptually merged/partitioned structures, as long as some monotonic predicate lets you decide which half to keep.

Interviewers ask about this topic because it tests whether a candidate recognizes when O(log n) is achievable versus settling for O(n), and whether they can correctly handle binary search's classic off-by-one pitfalls (loop invariants, inclusive vs. exclusive bounds, avoiding infinite loops). Rotated/modified sorted arrays and merging sorted structures are common variations that test deeper understanding beyond memorizing the textbook binary search template.

## When to Use
- The input is sorted, or can be cheaply sorted, and you need to find/count/bound something
- "Find target in O(log n)" or any explicit sorted-array search
- The array is sorted but "rotated" or otherwise perturbed in a structured way
- You need the k-th smallest/largest element or a median across one or more sorted structures
- You can binary search on the *answer* itself (a monotonic predicate over possible answers)

## Key Techniques
- Classic binary search template: `lo`, `hi`, `mid`, narrowing based on a comparison
- Detecting which half of a rotated sorted array is properly ordered, then deciding which half to search
- Binary search on the answer space when a feasibility check is monotonic
- Partition-based binary search across two arrays to find a combined median in logarithmic time
- Careful boundary handling: inclusive vs. exclusive ranges, avoiding infinite loops on `lo == hi - 1`

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Binary search (sorted array) | O(log n) | O(1) | Search space halves each iteration |
| Binary search (rotated sorted array) | O(log n) | O(1) | Still halves search space after determining which half is sorted |
| Comparison sort (e.g. Timsort via `sorted()`) | O(n log n) | O(n) | Divide-and-conquer / merge-based sorting lower bound |
| Median of two sorted arrays (partition search) | O(log(min(m, n))) | O(1) | Binary search over the partition point of the smaller array |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Binary Search | #704 | [easy_binary_search.py](easy_binary_search.py) |
| Medium | Search in Rotated Sorted Array | #33 | [medium_search_in_rotated_sorted_array.py](medium_search_in_rotated_sorted_array.py) |
| Hard | Median of Two Sorted Arrays | #4 | [hard_median_of_two_sorted_arrays.py](hard_median_of_two_sorted_arrays.py) |
