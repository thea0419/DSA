"""
Problem: Redundant Connection (LeetCode #684, Medium)

Description:
A tree with n nodes originally had n-1 edges. One extra edge was added,
creating exactly one cycle and making the graph no longer a tree. Given
`edges`, a list of n edges (each `[u, v]`, 1-indexed) describing this graph,
return the edge that can be removed to restore it to a tree. If multiple
edges could be removed, return the one that appears last in the input.
Example: edges = [[1,2],[1,3],[2,3]] -> [2,3] (removing it breaks the
1-2-3 cycle and the input order says [2,3] came after [1,2] and [1,3]).

Approach:
Process edges in the given order using Union-Find. For each edge (u, v),
check whether u and v are already in the same connected component (i.e.
`find(u) == find(v)`): if so, this edge is redundant — it connects two
nodes already reachable from each other, creating the cycle — so return it
immediately. Otherwise, union them and continue. Because we scan edges in
input order and return on the first redundant one found, this naturally
finds the *last* edge (in input order) that completes a cycle, matching the
problem's tie-breaking rule. Path compression and union by rank keep this
near-linear; a DFS-based cycle check re-run after each edge would cost more
at O(n^2).

Time Complexity: O(n * alpha(n)) — n edges processed, each with near-constant amortized union/find.
Space Complexity: O(n) — parent and rank arrays over n nodes.
"""

from typing import List


class DisjointSet:
    def __init__(self, n: int):
        self.parent = list(range(n + 1))  # 1-indexed nodes; index 0 unused
        self.rank = [0] * (n + 1)

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """Union x and y; return False if they were already connected."""
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        return True


def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """Return the edge that can be removed to make the graph a tree again."""
    n = len(edges)
    dsu = DisjointSet(n)

    for u, v in edges:
        if not dsu.union(u, v):
            return [u, v]

    return []  # unreachable given problem guarantees


if __name__ == "__main__":
    # Normal case.
    assert find_redundant_connection([[1, 2], [1, 3], [2, 3]]) == [2, 3]

    # Normal case with a larger cycle formed later.
    assert find_redundant_connection(
        [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
    ) == [1, 4]

    # Edge case: smallest possible cycle (2 nodes, 2 edges between them
    # isn't valid per constraints, so use the smallest valid n=3 triangle
    # where the redundant edge is the very first duplicate closure).
    assert find_redundant_connection([[1, 2], [2, 3], [1, 3]]) == [1, 3]

    # Tricky case: redundant edge does not directly repeat an existing edge
    # but closes a cycle through several intermediate nodes.
    assert find_redundant_connection(
        [[1, 2], [1, 3], [2, 4], [3, 4]]
    ) == [3, 4]

    print("All tests passed.")
