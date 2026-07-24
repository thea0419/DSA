# Linked Lists

## Overview
A linked list is a sequence of nodes where each node holds a value and a pointer (reference) to the next node, instead of living at a contiguous memory offset like an array. This trades away O(1) random access for O(1) insertion/deletion at a known position, since no elements need to be shifted. Singly linked lists point only forward; doubly linked lists also point backward.

The core interview skill is pointer manipulation: rewiring `next` references correctly without losing access to the rest of the list, often while using only a constant number of extra pointer variables. Classic patterns include the "dummy head" trick to simplify edge cases at the head of the list, fast/slow pointers for cycle detection or finding the middle, and iterative reversal by tracking `prev`, `curr`, and `next` simultaneously.

Interviewers ask linked list questions because they isolate pure pointer/reference reasoning from array-indexing convenience — a candidate has to track state across nodes explicitly, which reveals how carefully they reason about mutation and aliasing.

## When to Use
- The problem explicitly gives a linked list (singly or doubly) as input/output.
- Phrases like "reverse the list", "merge lists", "detect a cycle", "middle node", or "kth from the end".
- You need O(1) insertion/deletion given a pointer to the node, without shifting other elements.
- The problem involves combining or restructuring multiple lists (e.g., merging k sorted lists).

## Key Techniques
- Dummy/sentinel head node to avoid special-casing operations that affect the real head.
- Fast/slow (tortoise-and-hare) pointers for cycle detection (Floyd's algorithm) and finding the middle node.
- Iterative reversal using three pointers: `prev`, `curr`, `next_node`.
- Min-heap or divide-and-conquer merging when combining more than two sorted lists.
- Carrying state (like a carry digit) across node traversal for arithmetic-on-lists problems.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Access by index | O(n) | O(1) | Must walk from the head, no random access |
| Insert/delete at known node | O(1) | O(1) | Only pointer rewiring, no shifting |
| Search by value | O(n) | O(1) | Must traverse until found |
| Reverse (iterative) | O(n) | O(1) | One pass rewiring `next` pointers |
| Merge k sorted lists (heap) | O(n log k) | O(k) | Heap of size k, n total nodes popped/pushed once |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Reverse Linked List | #206 | [easy_reverse_linked_list.py](easy_reverse_linked_list.py) |
| Medium | Add Two Numbers | #2 | [medium_add_two_numbers.py](medium_add_two_numbers.py) |
| Hard | Merge k Sorted Lists | #23 | [hard_merge_k_sorted_lists.py](hard_merge_k_sorted_lists.py) |
