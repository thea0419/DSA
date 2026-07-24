# Trees (Binary Trees / BST)

## Overview
A tree is a hierarchical, recursive data structure made of nodes connected by edges, where each node has at most one parent and zero or more children. A binary tree restricts each node to at most two children (`left` and `right`); a binary search tree (BST) additionally maintains the invariant that every node's left subtree contains smaller values and its right subtree contains larger values. Trees model naturally recursive problems: file systems, parsers, decision structures, and hierarchical relationships.

The core intuition for almost every tree problem is that the whole tree's answer can be expressed in terms of its subtrees' answers — this makes recursion (DFS) the default tool, with an explicit stack or queue (BFS) used when you need level-by-level or shortest-path behavior instead.

Interviewers ask about trees because they test whether a candidate can think recursively, correctly define base cases, and reason about what information needs to flow *down* the tree (parameters) versus *up* the tree (return values). They also open the door to BSTs, tries, segment trees, and heaps, which are trees with extra structural guarantees.

## When to Use
- The problem explicitly mentions a binary tree, N-ary tree, or BST
- You need hierarchical or nested relationships (ancestors, descendants, subtrees)
- Level-by-level processing or "shortest path in an unweighted hierarchy" (BFS)
- Path-related questions: root-to-leaf paths, path sums, diameter, path with max/min value
- Validating or exploiting sorted-order properties (BST in-order traversal is sorted)

## Key Techniques
- DFS recursion: pre-order, in-order, post-order traversal
- BFS with a queue for level-order traversal
- Passing state down via function parameters (e.g., current depth, running sum)
- Returning aggregated state up via return values (e.g., height, count, best-so-far)
- Using a "global"/nonlocal accumulator when the answer isn't a simple subtree result (e.g., max path sum, diameter)
- BST property to prune search space (like binary search)

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| DFS traversal (any order) | O(n) | O(h) | Visits every node once; recursion stack depth equals tree height h |
| BFS level-order traversal | O(n) | O(w) | Visits every node once; queue holds at most one level's width w |
| BST search/insert/delete (balanced) | O(log n) | O(1) or O(log n) recursive | Halves search space each step |
| BST search/insert/delete (skewed) | O(n) | O(n) | Degenerates to a linked list |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Maximum Depth of Binary Tree | #104 | [easy_maximum_depth_of_binary_tree.py](easy_maximum_depth_of_binary_tree.py) |
| Medium | Binary Tree Level Order Traversal | #102 | [medium_binary_tree_level_order_traversal.py](medium_binary_tree_level_order_traversal.py) |
| Hard | Binary Tree Maximum Path Sum | #124 | [hard_binary_tree_maximum_path_sum.py](hard_binary_tree_maximum_path_sum.py) |
