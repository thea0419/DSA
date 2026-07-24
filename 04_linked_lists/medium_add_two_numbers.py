"""
Problem: Add Two Numbers (LeetCode #2, Medium)

Description:
You are given two non-empty linked lists representing two non-negative
integers. The digits are stored in reverse order, and each node contains a
single digit. Add the two numbers and return the sum as a linked list in
the same reverse-digit format. Example: l1 = 2 -> 4 -> 3 (representing 342),
l2 = 5 -> 6 -> 4 (representing 465) -> output 7 -> 0 -> 8 (representing 807).

Approach:
Since digits are already stored least-significant-first, this mirrors
elementary school addition: walk both lists simultaneously from the head,
summing corresponding digits plus a running carry, emitting one output
digit (`sum % 10`) per step and carrying the rest (`sum // 10`) into the
next step. Continue until both lists are exhausted and there's no carry
left. Using a dummy head node avoids special-casing the first output node.
This is O(n) and avoids converting the lists to integers (which would break
for arbitrarily large numbers beyond native integer/string length limits in
other languages, though Python handles big ints natively — the list-based
approach is still the expected linear-time technique).

Time Complexity: O(max(n, m)) — n, m are the lengths of the two lists; one
pass through the longer list.
Space Complexity: O(max(n, m)) — for the output list (excluding the
input/output, this uses O(1) extra state: sum and carry).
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


def add_two_numbers(
    l1: Optional[ListNode], l2: Optional[ListNode]
) -> Optional[ListNode]:
    """Add two numbers represented as reverse-order digit linked lists."""
    dummy = ListNode()
    tail = dummy
    carry = 0

    while l1 is not None or l2 is not None or carry:
        digit_sum = carry
        if l1 is not None:
            digit_sum += l1.val
            l1 = l1.next
        if l2 is not None:
            digit_sum += l2.val
            l2 = l2.next

        carry, digit = divmod(digit_sum, 10)
        tail.next = ListNode(digit)
        tail = tail.next

    return dummy.next


if __name__ == "__main__":
    result = add_two_numbers(build_list([2, 4, 3]), build_list([5, 6, 4]))
    assert list_to_values(result) == [7, 0, 8]  # 342 + 465 = 807

    result2 = add_two_numbers(build_list([0]), build_list([0]))
    assert list_to_values(result2) == [0]  # edge case: adding zero to zero

    result3 = add_two_numbers(
        build_list([9, 9, 9, 9, 9, 9, 9]), build_list([9, 9, 9, 9])
    )
    assert list_to_values(result3) == [8, 9, 9, 9, 0, 0, 0, 1]  # carry cascades

    result4 = add_two_numbers(build_list([5]), build_list([5]))
    assert list_to_values(result4) == [0, 1]  # single-digit carry produces new node

    result5 = add_two_numbers(build_list([1, 8]), build_list([0]))
    assert list_to_values(result5) == [1, 8]  # different-length lists, no carry
    print("All tests passed.")
