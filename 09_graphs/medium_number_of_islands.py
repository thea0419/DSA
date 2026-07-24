"""
Problem: Number of Islands (LeetCode #200, Medium)

Description:
Given an m x n 2D binary grid where '1' represents land and '0' represents
water, return the number of islands. An island is formed by connecting
adjacent lands horizontally or vertically (4-directional) and is surrounded
by water. Example: grid = [["1","1","0","0"],["1","1","0","0"],
["0","0","1","0"],["0","0","0","1"]] has 3 islands (the top-left 2x2 block,
the single '1' in the middle, and the single '1' in the bottom-right).

Approach:
Scan every cell; whenever an unvisited '1' is found, it marks the start of
a brand-new island, so increment the island count and run DFS (or BFS) to
"sink" the entire connected landmass by marking every reachable '1' as
visited (here, by flipping it to '0' in place to avoid extra memory for a
visited set). This ensures each island is only counted once, since every
cell belonging to it gets consumed before the scan continues. The overall
scan-and-flood-fill pattern is the standard approach; an alternative is
union-find, unioning adjacent land cells and counting distinct roots.

Time Complexity: O(m*n) — every cell is visited by the outer scan once, and consumed by DFS at most once.
Space Complexity: O(m*n) — worst-case recursion depth if the entire grid is one connected island.
"""

from typing import List


def num_islands(grid: List[List[str]]) -> int:
    """Return the number of islands (connected groups of '1's) in the grid."""
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])

    def sink(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if grid[r][c] != "1":
            return
        grid[r][c] = "0"  # mark visited by sinking the land
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)

    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                islands += 1
                sink(r, c)

    return islands


if __name__ == "__main__":
    # Normal case: 3 separate islands.
    grid1 = [
        list("1100"),
        list("1100"),
        list("0010"),
        list("0001"),
    ]
    assert num_islands(grid1) == 3

    # Edge case: no land at all.
    grid2 = [list("0000"), list("0000")]
    assert num_islands(grid2) == 0

    # Edge case: single cell that is land.
    assert num_islands([["1"]]) == 1

    # Tricky case: one giant connected island shaped like a plus sign, plus
    # a diagonal '1' that should NOT connect (only 4-directional adjacency).
    grid3 = [
        list("01000"),
        list("11111"),
        list("01000"),
        list("00010"),
    ]
    # Row 0 col1, row1 all, row2 col1 form one island; row3 col3 is a lone
    # second island (diagonal to row2's land, not adjacent).
    assert num_islands(grid3) == 2

    print("All tests passed.")
