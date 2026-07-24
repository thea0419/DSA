"""
Problem: Binary Tree Maximum Path Sum (LeetCode #124, Hard)

Description:
A path in a binary tree is any sequence of nodes where each pair of adjacent
nodes is connected by an edge, and a node may appear at most once. The path
does not need to pass through the root. Given the root of a binary tree,
return the maximum possible sum of node values along any such path. Node
values may be negative. For example, tree [-10,9,20,null,null,15,7] has
maximum path sum 42, via the path 15 -> 20 -> 7.

Approach:
Do a post-order DFS where each call computes two different things:
1. It returns to its parent the best "single-branch" sum extending upward
   through this node (node.val plus the better of its left/right downward
   contributions, clipped at 0 since a negative branch should be dropped).
2. Along the way, it updates a nonlocal "best" tracker with the best "through
   this node" path, which is allowed to use BOTH children simultaneously
   (node.val + left contribution + right contribution) since that path bends
   at this node and cannot be extended further up.
The key insight is that what you can *return upward* (a single branch) is
different from what you can *use as a complete path* (up to two branches),
so both quantities must be computed at every node. A brute-force alternative
would enumerate all root-to-node paths and combine pairs, which is far more
expensive.

Time Complexity: O(n) — each node is visited once in the post-order traversal.
Space Complexity: O(h) — recursion stack depth equals tree height h.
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


def max_path_sum(root: Optional[TreeNode]) -> int:
    """Return the maximum sum of any downward-bending path in the tree."""
    best = float("-inf")

    def max_gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0

        # Never take a negative contribution from a child branch.
        left_gain = max(max_gain(node.left), 0)
        right_gain = max(max_gain(node.right), 0)

        # Best path that bends at this node, using both children.
        path_through_node = node.val + left_gain + right_gain
        best = max(best, path_through_node)

        # What we can actually return upward: only one branch.
        return node.val + max(left_gain, right_gain)

    max_gain(root)
    return int(best)


if __name__ == "__main__":
    # Normal case.
    tree1 = build_tree([-10, 9, 20, None, None, 15, 7])
    assert max_path_sum(tree1) == 42

    # Edge case: single node.
    assert max_path_sum(build_tree([1])) == 1

    # Edge case: single negative node (must still be included, path can't be empty).
    assert max_path_sum(build_tree([-3])) == -3

    # Tricky case: all negative values, best path is the least negative single node.
    tree2 = build_tree([-2, -1])
    assert max_path_sum(tree2) == -1

    # Tricky case: simple positive path [1,2,3] -> best path 2->1->3 = 6.
    tree3 = build_tree([1, 2, 3])
    assert max_path_sum(tree3) == 6

    print("All tests passed.")
