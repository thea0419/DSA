"""
Problem: Binary Tree Level Order Traversal (LeetCode #102, Medium)

Description:
Given the root of a binary tree, return the values of its nodes grouped by
level, from top to bottom, as a list of lists (left to right within each
level). For example, the tree [3,9,20,null,null,15,7] should produce
[[3],[9,20],[15,7]]. An empty tree returns an empty list.

Approach:
Use BFS with a queue. Process the tree one level at a time: at the start of
each iteration the queue holds exactly the nodes of the current level, so we
snapshot its size, pop that many nodes, collect their values, and push their
children for the next level. This naturally separates levels without needing
to track depth explicitly. A DFS alternative also works: recurse with a depth
parameter and append to `result[depth]`, creating a new sublist when depth
reaches len(result).

Time Complexity: O(n) — every node is enqueued and dequeued exactly once.
Space Complexity: O(n) — the queue holds up to the widest level (O(n) worst case) and the output holds every node's value.
"""

from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build a binary tree from a LeetCode-style level-order list with None gaps."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values):
            left_val = values[i]
            i += 1
            if left_val is not None:
                node.left = TreeNode(left_val)
                queue.append(node.left)
        if i < len(values):
            right_val = values[i]
            i += 1
            if right_val is not None:
                node.right = TreeNode(right_val)
                queue.append(node.right)
    return root


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """Return node values grouped by level, top to bottom, left to right."""
    if root is None:
        return []

    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        level_values = []
        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level_values)
    return result


if __name__ == "__main__":
    # Normal case.
    tree1 = build_tree([3, 9, 20, None, None, 15, 7])
    assert level_order(tree1) == [[3], [9, 20], [15, 7]]

    # Edge case: empty tree.
    assert level_order(None) == []

    # Edge case: single node.
    assert level_order(build_tree([1])) == [[1]]

    # Tricky case: unbalanced tree with gaps at different levels.
    tree2 = build_tree([1, 2, 3, 4, None, None, 5])
    assert level_order(tree2) == [[1], [2, 3], [4, 5]]

    print("All tests passed.")
