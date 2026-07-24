"""
Problem: Design Add and Search Words Data Structure (LeetCode #211, Medium)

Description:
Design a `WordDictionary` class that supports adding words and searching
for them, where a search word may contain the wildcard character '.' which
can match any single letter. Implement `add_word(word)` and
`search(word)`, both operating over lowercase English letters and '.'.
Example: add_word("bad"); add_word("dad"); add_word("mad");
search("pad") -> False; search("bad") -> True; search(".ad") -> True;
search("b..") -> True.

Approach:
Use the same trie structure as a standard Implement Trie, with a
`children` map and `is_end_of_word` flag per node. `add_word` is identical
to a normal trie insert. `search` needs DFS/backtracking instead of a
simple walk: process the query character by character; on a normal letter,
follow the matching child if it exists (fail otherwise); on '.', try EVERY
child at that position recursively, and succeed if any branch leads to a
full match. This turns wildcard search into a bounded fan-out DFS over the
trie rather than needing to enumerate all possible concrete words a
wildcard pattern could represent.

Time Complexity: add_word is O(L). search is O(L) for words without '.', up to O(26^L) worst case for a word of all wildcards (bounded in practice by the trie's actual branching).
Space Complexity: O(sum of all added word lengths) for the trie; O(L) recursion stack during search.
"""

from typing import Dict


class TrieNode:
    def __init__(self):
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end_of_word: bool = False


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end_of_word = True

    def search(self, word: str) -> bool:
        def dfs(node: TrieNode, index: int) -> bool:
            if index == len(word):
                return node.is_end_of_word

            ch = word[index]
            if ch == ".":
                return any(dfs(child, index + 1) for child in node.children.values())

            if ch not in node.children:
                return False
            return dfs(node.children[ch], index + 1)

        return dfs(self.root, 0)


if __name__ == "__main__":
    # Normal case, following the classic example.
    wd = WordDictionary()
    wd.add_word("bad")
    wd.add_word("dad")
    wd.add_word("mad")
    assert wd.search("pad") is False
    assert wd.search("bad") is True
    assert wd.search(".ad") is True
    assert wd.search("b..") is True

    # Edge case: search on an empty dictionary.
    empty_wd = WordDictionary()
    assert empty_wd.search("a") is False
    assert empty_wd.search(".") is False

    # Edge case: exact-length mismatch should fail even with wildcards.
    assert wd.search("ba") is False
    assert wd.search("badd") is False

    # Tricky case: all-wildcard query and multiple divergent matches.
    wd2 = WordDictionary()
    wd2.add_word("abc")
    wd2.add_word("abd")
    wd2.add_word("xyz")
    assert wd2.search("...") is True
    assert wd2.search("ab.") is True
    assert wd2.search("a.c") is True
    assert wd2.search("..z") is True
    assert wd2.search("..y") is False

    print("All tests passed.")
