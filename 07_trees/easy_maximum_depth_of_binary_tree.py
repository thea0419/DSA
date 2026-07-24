"""
Problem: Maximum Depth of Binary Tree (LeetCode #104, Easy)

Description:
Given the root of a binary tree, return its maximum depth, i.e., the number
of nodes along the longest path from the root node down to the farthest leaf
node. An empty tree has depth 0. For example, the tree [3,9,20,null,null,15,7]
(root 3, left child 9, right child 20, and 20's children 15 and 7) has maximum
depth 3, via the path 3 -> 20 -> 15 (or 3 -> 20 -> 7).

Approach:
Use simple recursive DFS. The depth of a tree rooted at `node` is 1 (for the
node itself) plus the max depth of its left and right subtrees. The base case
is a null node, which has depth 0. This is the classic "answer in terms of
subtree answers" pattern. A brute-force alternative would be iterative BFS
counting levels, which also works in O(n) time but uses an explicit queue.

Time Complexity: O(n) — every node is visited exactly once.
Space Complexity: O(h) — recursion stack depth equals the tree height h (O(n) worst case for a skewed tree, O(log n) for a balanced one).
"""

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
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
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


def max_depth(root: Optional[TreeNode]) -> int:
    """Return the maximum depth (node count on the longest root-to-leaf path)."""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


if __name__ == "__main__":
    # Normal case: balanced-ish tree.
    tree1 = build_tree([3, 9, 20, None, None, 15, 7])
    assert max_depth(tree1) == 3

    # Edge case: empty tree.
    assert max_depth(None) == 0

    # Edge case: single node.
    assert max_depth(build_tree([1])) == 1

    # Tricky case: skewed tree (all left children), built directly since a
    # level-order list would need many None gaps.
    left_skewed = TreeNode(1)
    left_skewed.left = TreeNode(2)
    left_skewed.left.left = TreeNode(3)
    left_skewed.left.left.left = TreeNode(4)
    assert max_depth(left_skewed) == 4

    print("All tests passed.")
