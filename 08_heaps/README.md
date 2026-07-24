# Heaps / Priority Queues

## Overview
A heap is a complete binary tree, usually stored implicitly in an array, that satisfies the heap-order property: in a min-heap, every parent is less than or equal to its children (the reverse for a max-heap), which guarantees the smallest (or largest) element is always at the root. Because the tree is complete, it can be represented compactly in an array with implicit parent/child index arithmetic (`parent = (i-1)//2`, `children = 2i+1, 2i+2`), avoiding pointer overhead entirely.

The core intuition is that a heap trades full sorted order for a much cheaper guarantee: fast access to just the extreme element, with logarithmic-time insertion and removal. This makes heaps the natural backing structure for a priority queue — a queue where elements are served by priority rather than arrival order.

Interviewers ask about heaps because many problems only need "the k largest/smallest" or "the next best item" rather than a full sort, and recognizing that a heap gives you O(n log k) instead of O(n log n), or O(log n) per streaming update instead of re-sorting, is a key efficiency signal. Python's `heapq` module implements a min-heap directly on a list, so max-heap behavior is typically simulated by negating values.

## When to Use
- "Top K", "K largest/smallest", "K closest/most frequent" problems
- You need repeated access to the current minimum or maximum as the data set changes
- Merging multiple sorted sequences (k-way merge)
- Scheduling / greedy problems where you always process the "next best" item
- Streaming data where you need a running median, running max, or running min

## Key Techniques
- Use `heapq` (min-heap) directly; negate values to simulate a max-heap
- Maintain a heap of fixed size k to solve "top k" problems in O(n log k)
- Use a tuple `(priority, item)` to break ties or attach extra data to heap entries
- Two-heap technique (max-heap for lower half, min-heap for upper half) for running median
- `heapq.heapify` to build a heap from an existing list in O(n)

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Build heap (heapify) | O(n) | O(n) | Bottom-up sift-down amortizes to linear, not n log n |
| Push / pop | O(log n) | O(1) | Sift up/down along the tree height |
| Peek min/max | O(1) | O(1) | Root of the heap is always the extreme element |
| Top-k via heap | O(n log k) | O(k) | One push/pop of size-k heap per element |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Last Stone Weight | #1046 | [easy_last_stone_weight.py](easy_last_stone_weight.py) |
| Medium | Top K Frequent Elements | #347 | [medium_top_k_frequent_elements.py](medium_top_k_frequent_elements.py) |
| Hard | Find Median from Data Stream | #295 | [hard_find_median_from_data_stream.py](hard_find_median_from_data_stream.py) |
