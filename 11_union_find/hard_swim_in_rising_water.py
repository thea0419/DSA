"""
Problem: Swim in Rising Water (LeetCode #778, Hard)

Description:
You are given an n x n grid where `grid[r][c]` is the elevation at that
cell. Starting at the top-left cell (0,0) at time t=0, you want to reach
the bottom-right cell (n-1,n-1). At time t, the water level is t, and you
may swim between two 4-directionally adjacent cells only if both of their
elevations are <= t. Return the least time t such that you can reach the
destination. Example: grid = [[0,2],[1,3]] -> answer 3, since at t=3 all
cells are submerged enough to traverse a path.

Approach:
This is a minimum-bottleneck-path problem: we want the path from start to
end that minimizes the maximum elevation encountered along it, since that
maximum is exactly the water level needed. This is solved elegantly with
Union-Find in the style of Kruskal's MST algorithm: sort all cells by
elevation, and process them in increasing order, unioning each newly
"opened" cell with any already-opened neighbors. After processing the cell
with elevation t, check whether start and end are already in the same
component — if so, t is the answer, since every cell used to connect them
has elevation <= t. An alternative approach is binary search on the answer
combined with a BFS/DFS reachability check at each candidate t, which is
O(n^2 log(max_elevation)) — comparable, but the union-find approach avoids
repeated re-traversal.

Time Complexity: O(n^2 * alpha(n^2)) — n^2 cells sorted (O(n^2 log n)) dominates; each union/find is near-constant amortized. Overall O(n^2 log n).
Space Complexity: O(n^2) — parent/rank arrays and elevation-to-index bookkeeping over all n^2 cells.
"""

from typing import List


class DisjointSet:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:
            return
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x
        self.parent[root_y] = root_x
        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


def swim_in_water(grid: List[List[int]]) -> int:
    """Return the minimum time t at which the top-left can reach the bottom-right."""
    n = len(grid)
    if n == 1:
        return grid[0][0]

    def index(r: int, c: int) -> int:
        return r * n + c

    dsu = DisjointSet(n * n)
    # Process cells in increasing order of elevation.
    cells = sorted(((grid[r][c], r, c) for r in range(n) for c in range(n)))

    opened = [[False] * n for _ in range(n)]
    start, end = index(0, 0), index(n - 1, n - 1)

    for elevation, r, c in cells:
        opened[r][c] = True
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and opened[nr][nc]:
                dsu.union(index(r, c), index(nr, nc))

        if dsu.connected(start, end):
            return elevation

    return -1  # unreachable given problem guarantees (grid is a permutation of 0..n^2-1)


if __name__ == "__main__":
    # Normal case.
    assert swim_in_water([[0, 2], [1, 3]]) == 3

    # Classic 5x5 example from the problem statement.
    grid2 = [
        [0, 1, 2, 3, 4],
        [24, 23, 22, 21, 5],
        [12, 13, 14, 15, 16],
        [11, 17, 18, 19, 20],
        [10, 9, 8, 7, 6],
    ]
    assert swim_in_water(grid2) == 16

    # Edge case: single cell, no swimming needed.
    assert swim_in_water([[5]]) == 5

    # Edge case: already-sorted elevations increasing left-to-right, top-to-
    # bottom; the direct path elevation is the bottleneck.
    assert swim_in_water([[0, 1], [2, 3]]) == 3

    print("All tests passed.")
