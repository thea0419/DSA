"""
Problem: Word Search II (LeetCode #212, Hard)

Description:
Given an m x n `board` of characters and a list of strings `words`, return
all words from the list that can be found on the board. A word is
constructed from letters of sequentially adjacent cells (horizontally or
vertically neighboring), and the same cell may not be used more than once
within a single word. Example: board = [["o","a","a","n"],["e","t","a","e"],
["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]
-> ["eat","oath"].

Approach:
A naive approach would run a separate DFS from every board cell for every
word (O(words * m*n * 4^L)), redoing a lot of duplicate work when words
share prefixes. Instead, build a single trie from all the words upfront so
shared prefixes are explored together. Then run one DFS from every board
cell, walking down the trie in lockstep with the board path: at each step,
if the current board letter isn't a child of the current trie node, prune
immediately; if the trie node is marked as a complete word, record it (and
clear the flag to avoid duplicate results). Mark visited cells temporarily
(e.g., with a placeholder character) and restore them on backtrack. As an
optimization, once a trie node's `children` becomes empty after a word is
found, it can be pruned from its parent to speed up later searches.

Time Complexity: O(m*n*4*3^(L-1)) where L is the max word length — DFS from each of the m*n cells explores up to 4 directions initially and 3 thereafter (no immediate backtrack), bounded by the trie depth.
Space Complexity: O(sum of word lengths) for the trie, plus O(L) recursion stack per DFS call.
"""

from typing import Dict, List, Optional


class TrieNode:
    def __init__(self):
        self.children: Dict[str, "TrieNode"] = {}
        self.word: Optional[str] = None  # set to the full word at end-of-word nodes


def build_trie(words: List[str]) -> TrieNode:
    """Build a trie from the word list, storing the full word at terminal nodes."""
    root = TrieNode()
    for word in words:
        node = root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.word = word
    return root


def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    """Return all words from `words` that can be traced out on the board."""
    if not board or not board[0]:
        return []

    root = build_trie(words)
    rows, cols = len(board), len(board[0])
    found: List[str] = []

    def dfs(r: int, c: int, node: TrieNode) -> None:
        ch = board[r][c]
        if ch not in node.children:
            return

        next_node = node.children[ch]
        if next_node.word is not None:
            found.append(next_node.word)
            next_node.word = None  # avoid duplicate results for the same word

        board[r][c] = "#"  # mark visited
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, next_node)
        board[r][c] = ch  # restore on backtrack

        # Prune leaf trie nodes with no remaining words to speed up later searches.
        if not next_node.children:
            del node.children[ch]

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)

    return found


if __name__ == "__main__":
    # Normal case, following the classic example.
    board1 = [
        list("oaan"),
        list("etae"),
        list("ihkr"),
        list("iflv"),
    ]
    result1 = find_words(board1, ["oath", "pea", "eat", "rain"])
    assert set(result1) == {"oath", "eat"}

    # Edge case: no word in the list can be found.
    board2 = [list("ab"), list("cd")]
    assert find_words(board2, ["xyz"]) == []

    # Edge case: single-letter word directly on the board.
    board3 = [list("a")]
    assert find_words(board3, ["a"]) == ["a"]

    # Tricky case: word longer than available unique path (would require
    # reusing a cell) should NOT be found.
    board4 = [list("aa")]
    assert find_words(board4, ["aaa"]) == []

    # Tricky case: overlapping words sharing a prefix, both present on board.
    board5 = [
        list("ab"),
        list("cd"),
    ]
    result5 = find_words(board5, ["ab", "abc", "abdc"])
    # "ab" is directly readable; "abc" would need a->b->c which isn't
    # adjacent (b is at (0,1), c is at (1,0) - not adjacent to b); "abdc"
    # reads a(0,0)->b(0,1)->d(1,1)->c(1,0), all adjacent in sequence.
    assert set(result5) == {"ab", "abdc"}

    print("All tests passed.")
