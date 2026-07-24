# Union-Find (Disjoint Set)

## Overview
Union-Find (also called Disjoint Set Union, DSU) is a data structure that tracks a partition of elements into disjoint groups and supports two core operations very efficiently: `find(x)` (which group does x belong to, identified by a representative "root") and `union(x, y)` (merge x's and y's groups into one). Internally it's usually an array `parent[]` where each element points toward its group's root, forming shallow trees rather than one tree per group.

The core intuition is that many "are these connected?" or "merge these into one group" problems don't need a full graph traversal every time a new connection appears — union-find answers connectivity queries in near-constant time by maintaining the grouping incrementally as edges/connections are processed, rather than re-running BFS/DFS from scratch. Two optimizations make this fast in practice: path compression (during `find`, flatten the path so future lookups are faster) and union by rank/size (always attach the smaller tree under the larger tree's root), which together give near O(1) amortized operations.

Interviewers ask about union-find because it's the cleanest tool for detecting cycles while building a graph incrementally, grouping items by connectivity (friend circles, provinces, accounts), and certain minimum-spanning-tree / threshold problems (like "the minimum time until two points are connected") where edges are processed in sorted order. Note: the "easy" slot problem in this topic (Number of Provinces) is officially labeled Medium on LeetCode, but it is chosen here as the most foundational union-find problem to build intuition before tackling harder variants.

## When to Use
- "How many connected groups / provinces / circles / clusters" questions given pairwise connections
- Detecting whether adding an edge would create a cycle (Redundant Connection)
- Incrementally processing edges/connections and answering connectivity queries after each one
- Threshold/Kruskal's-MST-style problems: sort edges by weight and union until a condition is met
- Grouping items via equivalence relations (accounts merge, similar strings, etc.)

## Key Techniques
- Array-based `parent[]` (and `rank[]` or `size[]`) representation
- Path compression: point every visited node directly to the root during `find`
- Union by rank/size: attach the smaller/shallower tree under the larger/deeper tree's root
- Counting the number of distinct roots (or decrementing a counter on each successful union) to answer "how many groups" questions
- Processing edges in sorted order for threshold-style problems (binary search + union-find, or Kruskal's-style incremental union)

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| find (with path compression + union by rank) | O(alpha(n)) amortized | O(n) | Inverse Ackermann function, effectively constant for all practical n |
| union (with path compression + union by rank) | O(alpha(n)) amortized | O(n) | One or two find calls plus O(1) re-parenting |
| Build DSU over n elements | O(n) | O(n) | Initialize parent[i] = i and rank[i] = 0 for all n elements |
| Process m edges (n elements) | O(m * alpha(n)) | O(n) | m union/find calls, each near-constant amortized |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Number of Provinces | #547 | [easy_number_of_provinces.py](easy_number_of_provinces.py) |
| Medium | Redundant Connection | #684 | [medium_redundant_connection.py](medium_redundant_connection.py) |
| Hard | Swim in Rising Water | #778 | [hard_swim_in_rising_water.py](hard_swim_in_rising_water.py) |
