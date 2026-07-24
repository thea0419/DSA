"""
Problem: Flood Fill (LeetCode #733, Easy)

Description:
You are given an `image` represented as an m x n grid of integers, where
each integer is a pixel's color, along with a starting pixel `(sr, sc)` and
a new color. Perform a flood fill: starting from the given pixel, change its
color to `color`, then repeat for every pixel that is 4-directionally
connected to it AND has the same original color as the starting pixel.
Return the modified image. Example: image = [[1,1,1],[1,1,0],[1,0,1]],
sr=1, sc=1, color=2 -> [[2,2,2],[2,2,0],[2,0,1]].

Approach:
This is a direct application of DFS/BFS flood fill on a grid, identical to
the "paint bucket" tool. Starting from (sr, sc), remember the original
color, then DFS to each of the 4 neighbors, recoloring any cell that matches
the original color and is still in bounds. A visited check is naturally
provided by comparing to the original color and recoloring immediately
(once recolored, a cell no longer matches the original color, so it won't
be revisited) — except we must guard the edge case where the new color
equals the old color, which would otherwise cause infinite recursion.

Time Complexity: O(m*n) — in the worst case every pixel shares the start color and is visited once.
Space Complexity: O(m*n) — recursion stack can grow to the size of the connected region in the worst case.
"""

from typing import List


def flood_fill(image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
    """Flood-fill the image starting at (sr, sc) with the new color."""
    original_color = image[sr][sc]
    if original_color == color:
        return image  # avoid infinite recursion when new color == old color

    rows, cols = len(image), len(image[0])

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        if image[r][c] != original_color:
            return
        image[r][c] = color
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    dfs(sr, sc)
    return image


if __name__ == "__main__":
    # Normal case.
    image1 = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    assert flood_fill(image1, 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]

    # Edge case: new color equals starting color (no-op).
    image2 = [[0, 0, 0], [0, 0, 0]]
    assert flood_fill(image2, 0, 0, 0) == [[0, 0, 0], [0, 0, 0]]

    # Edge case: single pixel image.
    assert flood_fill([[5]], 0, 0, 9) == [[9]]

    # Tricky case: starting pixel isolated from same-colored pixels elsewhere
    # (they should remain untouched since they're not connected).
    image3 = [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    assert flood_fill(image3, 0, 0, 3) == [[3, 0, 1], [0, 0, 0], [1, 0, 1]]

    print("All tests passed.")
