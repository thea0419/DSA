# Stacks & Queues

## Overview
A stack is a LIFO (last-in, first-out) structure supporting O(1) push and pop from one end; a queue is FIFO (first-in, first-out) supporting O(1) enqueue at one end and dequeue at the other. Both are typically backed by a dynamic array or linked list — in Python, `list` works well as a stack, and `collections.deque` is the standard queue (and double-ended stack) implementation because it gives O(1) operations at both ends, unlike `list.pop(0)` which is O(n).

The core intuition for stacks is "most recent unresolved thing" — matching brackets, undo history, or maintaining a monotonic sequence where new elements evict older ones that can no longer be the answer. The core intuition for queues is strict arrival order — level-order traversal, task scheduling, or sliding-window processing where the oldest element must be handled first. Monotonic stacks are a particularly high-leverage interview pattern: keeping a stack sorted (increasing or decreasing) lets you answer "next greater/smaller element" and histogram-area questions in a single linear pass.

Interviewers use these problems to see whether a candidate recognizes when order-of-processing constraints (LIFO vs FIFO) map onto a problem, since picking the right one turns an awkward O(n²) simulation into a clean O(n) pass.

## When to Use
- Matching or validating nested/paired symbols (parentheses, tags, expressions).
- Phrases like "next greater element", "daily temperatures", "largest rectangle", or "undo/redo".
- You need to process elements in strict arrival order (queue) or need to peek/pop only the most recent element (stack).
- A monotonic (increasing or decreasing) sequence would let you discard now-irrelevant earlier elements permanently.

## Key Techniques
- Explicit stack (Python `list`) for LIFO matching, backtracking state, or DFS iterative simulation.
- `collections.deque` for O(1) FIFO queues and sliding-window maximum/minimum tracking.
- Monotonic stack: maintain elements in increasing or decreasing order, popping whenever the invariant would be violated, to answer "next greater/smaller" in O(n).
- Two stacks (or a stack + running max) to implement a min/max-stack with O(1) query.
- Index-based monotonic stack for computing areas/spans relative to array positions (e.g., histogram problems).

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Push / pop (stack) | O(1) | O(1) | Operates only on one end of the underlying array/list |
| Enqueue / dequeue (deque-backed queue) | O(1) | O(1) | `deque` supports O(1) at both ends |
| Monotonic stack pass | O(n) | O(n) | Each element is pushed and popped at most once total |
| Peek / min-max stack query | O(1) | O(1) | Top of stack or auxiliary min/max tracked alongside |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Valid Parentheses | #20 | [easy_valid_parentheses.py](easy_valid_parentheses.py) |
| Medium | Daily Temperatures | #739 | [medium_daily_temperatures.py](medium_daily_temperatures.py) |
| Hard | Largest Rectangle in Histogram | #84 | [hard_largest_rectangle_in_histogram.py](hard_largest_rectangle_in_histogram.py) |
