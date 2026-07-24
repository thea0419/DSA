"""
Problem: Number of Provinces (LeetCode #547, officially Medium; used here as
the foundational "easy" union-find problem)

Description:
There are `n` cities. `is_connected` is an n x n matrix where
`is_connected[i][j] == 1` if city i and city j are directly connected, and
0 otherwise (the matrix is symmetric with 1s on the diagonal). A province is
a group of directly or indirectly connected cities. Return the total number
of provinces. Example: is_connected = [[1,1,0],[1,1,0],[0,0,1]] -> 2
provinces: {0,1} and {2}.

Approach:
Treat each city as an element in a Union-Find structure. For every pair
(i, j) with i < j where is_connected[i][j] == 1, union them. After
processing the whole matrix, count the number of distinct roots (or,
more efficiently, start a counter at n and decrement it every time a union
actually merges two previously-separate groups). Path compression and
union by rank keep each union/find call near O(1) amortized. A DFS/BFS
flood-fill over the adjacency matrix would also solve this in O(n^2), but
union-find generalizes better when connections arrive incrementally rather
than as a full matrix.

Time Complexity: O(n^2 * alpha(n)) — scanning the n x n matrix dominates; alpha(n) is the near-constant inverse Ackermann factor per union/find.
Space Complexity: O(n) — parent and rank arrays over n cities.
"""

from typing import List


class DisjointSet:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # number of distinct groups

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return
        # Union by rank: attach the shallower tree under the deeper one.
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1
        self.count -= 1


def find_circle_num(is_connected: List[List[int]]) -> int:
    """Return the number of provinces (connected components of cities)."""
    n = len(is_connected)
    dsu = DisjointSet(n)

    for i in range(n):
        for j in range(i + 1, n):
            if is_connected[i][j] == 1:
                dsu.union(i, j)

    return dsu.count


if __name__ == "__main__":
    # Normal case.
    assert find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2

    # Edge case: fully connected -> 1 province.
    assert find_circle_num([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1

    # Edge case: no connections at all -> every city is its own province.
    assert find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3

    # Edge case: single city.
    assert find_circle_num([[1]]) == 1

    # Tricky case: chain of indirect connections (0-1, 1-2, 2-3 but not
    # 0-3 directly) should still merge into a single province.
    chain = [
        [1, 1, 0, 0],
        [1, 1, 1, 0],
        [0, 1, 1, 1],
        [0, 0, 1, 1],
    ]
    assert find_circle_num(chain) == 1

    print("All tests passed.")
