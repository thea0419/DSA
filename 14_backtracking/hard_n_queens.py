"""
Problem: N-Queens (LeetCode #51, Hard)

Description:
The n-queens puzzle asks you to place n chess queens on an n x n chessboard
such that no two queens attack each other (no shared row, column, or
diagonal). Given an integer n, return all distinct solutions, where each
solution is a list of strings representing the board with 'Q' for a queen
and '.' for an empty cell. For example, n = 4 has exactly 2 solutions.

Approach:
Place queens one row at a time via backtracking, since two queens can never
share a row this guarantees no row conflicts by construction. For each row,
try every column and check whether it conflicts with previously placed
queens: same column, or same diagonal. Instead of scanning all placed
queens each time (O(n) per check), track three sets: used columns, and two
diagonal identities — "col - row" is constant along one diagonal direction
and "col + row" is constant along the other — giving O(1) conflict checks.
When all n rows have a queen placed, record the board. This prunes far
earlier than a brute-force placement of n queens onto n^2 cells checked
after the fact.

Time Complexity: O(n!) worst case — row 1 has n choices, row 2 has at most
n-1 remaining valid columns, etc., pruned further by diagonal conflicts.
Space Complexity: O(n) — recursion depth plus the three conflict-tracking sets, excluding output.
"""

from typing import List, Optional


def solve_n_queens(n: int) -> List[List[str]]:
    """Return all distinct solutions to the n-queens puzzle as board strings."""
    result: List[List[str]] = []
    cols_used: set = set()
    diag1_used: set = set()  # row - col constant
    diag2_used: set = set()  # row + col constant
    queen_col_per_row: List[int] = []  # queen_col_per_row[row] = column of queen in that row

    def backtrack(row: int) -> None:
        if row == n:
            board = []
            for r in range(n):
                c = queen_col_per_row[r]
                board.append("." * c + "Q" + "." * (n - c - 1))
            result.append(board)
            return

        for col in range(n):
            if col in cols_used or (row - col) in diag1_used or (row + col) in diag2_used:
                continue
            # choose
            cols_used.add(col)
            diag1_used.add(row - col)
            diag2_used.add(row + col)
            queen_col_per_row.append(col)

            backtrack(row + 1)  # explore

            # un-choose
            cols_used.remove(col)
            diag1_used.remove(row - col)
            diag2_used.remove(row + col)
            queen_col_per_row.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    solutions_4 = solve_n_queens(4)
    assert len(solutions_4) == 2  # known count for n=4
    expected_4 = {
        (".Q..", "...Q", "Q...", "..Q."),
        ("..Q.", "Q...", "...Q", ".Q.."),
    }
    assert {tuple(sol) for sol in solutions_4} == expected_4

    assert len(solve_n_queens(1)) == 1  # trivial edge case: single queen fits
    assert solve_n_queens(1) == [["Q"]]
    assert solve_n_queens(2) == []  # edge case: no solution exists for n=2
    assert solve_n_queens(3) == []  # edge case: no solution exists for n=3
    assert len(solve_n_queens(8)) == 92  # classic known solution count for n=8
    print("All tests passed.")
