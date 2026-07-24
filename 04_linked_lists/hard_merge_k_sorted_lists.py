"""
Problem: Merge k Sorted Lists (LeetCode #23, Hard)

Description:
You are given an array of `k` linked lists, each sorted in ascending order.
Merge all the linked lists into one sorted linked list and return its head.
Example: lists = [[1,4,5],[1,3,4],[2,6]] -> [1,1,2,3,4,4,5,6].

Approach:
Use a min-heap keyed by node value (with a tie-breaking counter to avoid
comparing ListNode objects directly, since they aren't orderable). Seed the
heap with the head node of each of the k lists. Repeatedly pop the smallest
node, append it to the output list, and if that node has a `next`, push it
back onto the heap. This is the k-way merge pattern: at any point the heap
holds at most one "candidate" node per list, so the true global minimum
across all lists is always at the top. A brute-force approach would
concatenate all values and sort them in O(N log N) using O(N) extra space
for values, or merge lists pairwise in O(N*k); the heap approach is the
standard optimal technique.

Time Complexity: O(N log k) — N total nodes across all lists, each pushed
and popped from a heap of size at most k once.
Space Complexity: O(k) — the heap holds at most one node per input list
(output list space is not counted as "extra").
"""

import heapq
from itertools import count
from typing import List, Optional


class ListNode:
    """Standard singly linked list node."""

    def __init__(self, val: int = 0, next: "Optional[ListNode]" = None):
        self.val = val
        self.next = next


def build_list(values: List[int]) -> Optional[ListNode]:
    """Build a linked list from a Python list and return its head."""
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def list_to_values(head: Optional[ListNode]) -> List[int]:
    """Convert a linked list back into a Python list for easy comparison."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """Merge k sorted linked lists into one sorted linked list."""
    heap = []
    tie_breaker = count()  # avoids comparing ListNode objects on value ties

    for node in lists:
        if node is not None:
            heapq.heappush(heap, (node.val, next(tie_breaker), node))

    dummy = ListNode()
    tail = dummy

    while heap:
        _, _, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next is not None:
            heapq.heappush(heap, (node.next.val, next(tie_breaker), node.next))

    return dummy.next


if __name__ == "__main__":
    lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]
    assert list_to_values(merge_k_lists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]

    assert merge_k_lists([]) is None  # edge case: no lists at all
    assert merge_k_lists([None, None]) is None  # edge case: all-empty lists

    single = [build_list([7, 8, 9])]
    assert list_to_values(merge_k_lists(single)) == [7, 8, 9]  # only one list

    # tricky: many lists with duplicate values across lists
    dup_lists = [build_list([1, 1]), build_list([1, 1]), build_list([])]
    assert list_to_values(merge_k_lists(dup_lists)) == [1, 1, 1, 1]

    mixed = [build_list([]), build_list([5]), build_list([2, 9])]
    assert list_to_values(merge_k_lists(mixed)) == [2, 5, 9]
    print("All tests passed.")
