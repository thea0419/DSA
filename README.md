# DSA Interview Prep

A categorized collection of Data Structures & Algorithms problems for coding interviews, organized by topic. Every topic contains:

- A `README.md` explaining the data structure / algorithm, when to use it, key techniques, and the Big O of its core operations.
- Three solved problems — **Easy**, **Medium**, **Hard** — pulled from the most commonly asked interview / LeetCode questions for that topic.
- Each solution file has: problem statement, approach explanation, time/space complexity analysis, clean Python code, and runnable test cases.

## How to run tests

Run everything:

```bash
python3 run_all_tests.py
```

Run a single problem file directly:

```bash
python3 07_trees/medium_binary_tree_level_order_traversal.py
```

## Topics

| # | Topic | Folder | Easy | Medium | Hard |
|---|-------|--------|------|--------|------|
| 1 | Arrays | [01_arrays](01_arrays) | Best Time to Buy and Sell Stock (#121) | Product of Array Except Self (#238) | Trapping Rain Water (#42) |
| 2 | Strings | [02_strings](02_strings) | Valid Palindrome (#125) | Group Anagrams (#49) | Basic Calculator (#224) |
| 3 | Two Pointers & Sliding Window | [03_two_pointers_sliding_window](03_two_pointers_sliding_window) | Two Sum II - Sorted Array (#167) | Longest Substring Without Repeating Characters (#3) | Minimum Window Substring (#76) |
| 4 | Linked Lists | [04_linked_lists](04_linked_lists) | Reverse Linked List (#206) | Add Two Numbers (#2) | Merge k Sorted Lists (#23) |
| 5 | Stacks & Queues | [05_stacks_queues](05_stacks_queues) | Valid Parentheses (#20) | Daily Temperatures (#739) | Largest Rectangle in Histogram (#84) |
| 6 | Hashing | [06_hashing](06_hashing) | Two Sum (#1) | Subarray Sum Equals K (#560) | First Missing Positive (#41) |
| 7 | Trees | [07_trees](07_trees) | Maximum Depth of Binary Tree (#104) | Binary Tree Level Order Traversal (#102) | Binary Tree Maximum Path Sum (#124) |
| 8 | Heaps / Priority Queues | [08_heaps](08_heaps) | Last Stone Weight (#1046) | Top K Frequent Elements (#347) | Find Median from Data Stream (#295) |
| 9 | Graphs | [09_graphs](09_graphs) | Flood Fill (#733) | Number of Islands (#200) | Word Ladder (#127) |
| 10 | Tries | [10_tries](10_tries) | Implement Trie (Prefix Tree) (#208) | Design Add and Search Words Data Structure (#211) | Word Search II (#212) |
| 11 | Union-Find (Disjoint Set) | [11_union_find](11_union_find) | Number of Provinces (#547) | Redundant Connection (#684) | Swim in Rising Water (#778) |
| 12 | Sorting & Searching | [12_sorting_searching](12_sorting_searching) | Binary Search (#704) | Search in Rotated Sorted Array (#33) | Median of Two Sorted Arrays (#4) |
| 13 | Dynamic Programming | [13_dynamic_programming](13_dynamic_programming) | Climbing Stairs (#70) | Coin Change (#322) | Edit Distance (#72) |
| 14 | Backtracking | [14_backtracking](14_backtracking) | Subsets (#78) | Combination Sum (#39) | N-Queens (#51) |
| 15 | Greedy | [15_greedy](15_greedy) | Assign Cookies (#455) | Jump Game (#55) | Candy (#135) |
| 16 | Bit Manipulation | [16_bit_manipulation](16_bit_manipulation) | Single Number (#136) | Counting Bits (#338) | Maximum XOR of Two Numbers in an Array (#421) |
| 17 | Math & Number Theory | [17_math_number_theory](17_math_number_theory) | Palindrome Number (#9) | Pow(x, n) (#50) | Integer to English Words (#273) |
| 18 | Intervals | [18_intervals](18_intervals) | Meeting Rooms (#252, premium) | Merge Intervals (#56) | The Skyline Problem (#218) |

54 problems total (18 topics × 3 difficulties). A few "Easy" slots use the closest foundational problem for topics that have few true-Easy LeetCode entries (e.g. Tries, Union-Find, Backtracking) — each topic's own README notes the official LeetCode difficulty where it differs.

## Big-O cheat sheet (core data structure operations)

| Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array | O(1) | O(n) | O(n) | O(n) | O(1) append at end (amortized) |
| Dynamic Array (list) | O(1) | O(n) | O(1) amortized end / O(n) middle | O(n) | Python `list` |
| Linked List (singly) | O(n) | O(n) | O(1) at head/tail w/ pointer | O(1) w/ pointer | No random access |
| Stack | O(n) | O(n) | O(1) push | O(1) pop | LIFO |
| Queue | O(n) | O(n) | O(1) enqueue | O(1) dequeue | FIFO, use `collections.deque` |
| Hash Map / Set | O(1) avg, O(n) worst | O(1) avg | O(1) avg | O(1) avg | Worst case from collisions |
| Binary Search Tree (balanced) | O(log n) | O(log n) | O(log n) | O(log n) | Unbalanced BST degrades to O(n) |
| Heap (binary) | O(1) peek | O(n) | O(log n) | O(log n) | Get-min/max is O(1) |
| Trie | O(k) | O(k) | O(k) | O(k) | k = length of key |
| Union-Find | - | O(α(n)) | O(α(n)) | - | With path compression + union by rank |

## Big-O cheat sheet (common algorithms)

| Algorithm | Time | Space |
|---|---|---|
| Binary Search | O(log n) | O(1) |
| Merge Sort | O(n log n) | O(n) |
| Quick Sort | O(n log n) avg, O(n²) worst | O(log n) |
| Heap Sort | O(n log n) | O(1) |
| BFS / DFS (graph) | O(V + E) | O(V) |
| Dijkstra (binary heap) | O((V + E) log V) | O(V) |
| Dynamic Programming (typical 1D/2D) | O(n) to O(n·m) | O(n) to O(n·m), often reducible |

## Big-O complexity reference

| Notation | Name |
|---|---|
| O(1) | Constant |
| O(log n) | Logarithmic |
| O(n) | Linear |
| O(n log n) | Linearithmic |
| O(n²) | Quadratic |
| O(2ⁿ) | Exponential |
| O(n!) | Factorial |
