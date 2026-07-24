"""
Problem: Reverse Linked List (LeetCode #206, Easy)

Description:
Given the head of a singly linked list, reverse the list and return the new
head. Example: 1 -> 2 -> 3 -> 4 -> 5 -> None becomes
5 -> 4 -> 3 -> 2 -> 1 -> None.

Approach:
Walk the list once while maintaining three pointers: `prev` (the reversed
portion built so far, starting as None), `curr` (the node currently being
relinked), and a saved reference to `curr.next` (so we don't lose the rest
of the list once we overwrite `curr.next`). At each step, point `curr.next`
back at `prev`, then advance `prev` and `curr` forward by one node. When
`curr` becomes None, `prev` is the new head of the fully reversed list. This
is done in place with O(1) extra space, versus a brute-force approach of
copying values into a list, reversing that list, and writing the values
back (O(n) extra space).

Time Complexity: O(n) — each node's pointer is rewired exactly once.
Space Complexity: O(1) — only a constant number of pointer variables.
"""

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


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Reverse a singly linked list and return the new head."""
    prev = None
    curr = head

    while curr is not None:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    return prev


if __name__ == "__main__":
    assert list_to_values(reverse_list(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert list_to_values(reverse_list(build_list([1, 2]))) == [2, 1]
    assert reverse_list(build_list([])) is None  # edge case: empty list
    assert list_to_values(reverse_list(build_list([42]))) == [42]  # single node
    assert list_to_values(reverse_list(build_list([1, 1, 2, 2]))) == [2, 2, 1, 1]  # dupes
    print("All tests passed.")
