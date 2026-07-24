"""
Problem: Implement Trie (Prefix Tree) (LeetCode #208, officially Medium;
used here as the foundational "easy" trie problem)

Description:
Implement a `Trie` class that supports three operations: `insert(word)`
adds a word to the trie; `search(word)` returns True if the exact word has
been inserted; and `starts_with(prefix)` returns True if any inserted word
begins with the given prefix. All inputs consist of lowercase English
letters. Example: insert("apple"); search("apple") -> True;
search("app") -> False; starts_with("app") -> True.

Approach:
Each `TrieNode` holds a dictionary mapping a character to its child node,
plus a boolean flag indicating whether a word ends at that node. `insert`
walks the word character by character, creating child nodes as needed, and
marks the final node as an end-of-word. `search` and `starts_with` share a
helper that walks the trie following the given string's characters,
returning None early if a character isn't present; `search` additionally
requires that the node reached is flagged as an end-of-word, while
`starts_with` only requires that the walk completed successfully. This is
the standard trie implementation; the alternative of storing all words in a
plain list/set would make `starts_with` an O(n * L) scan instead of O(L).

Time Complexity: insert/search/starts_with are all O(L), L = length of the word/prefix.
Space Complexity: O(sum of all inserted word lengths) — worst case, no shared prefixes.
"""

from typing import Dict, Optional


class TrieNode:
    def __init__(self):
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end_of_word: bool = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end_of_word = True

    def _walk(self, s: str) -> Optional[TrieNode]:
        """Return the node reached by following s's characters, or None if absent."""
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end_of_word

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


if __name__ == "__main__":
    # Normal case, following the classic example.
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") is True
    assert trie.search("app") is False
    assert trie.starts_with("app") is True
    trie.insert("app")
    assert trie.search("app") is True

    # Edge case: empty trie has nothing.
    empty_trie = Trie()
    assert empty_trie.search("anything") is False
    assert empty_trie.starts_with("") is True  # empty prefix always "matches" the root

    # Tricky case: overlapping words where one is a prefix of another, and a
    # word that shares a prefix but diverges partway through.
    trie2 = Trie()
    trie2.insert("bat")
    trie2.insert("batman")
    trie2.insert("batman")  # duplicate insert should be harmless
    assert trie2.search("bat") is True
    assert trie2.search("batma") is False
    assert trie2.starts_with("batma") is True
    assert trie2.search("ba") is False
    assert trie2.starts_with("ba") is True
    assert trie2.starts_with("bax") is False

    print("All tests passed.")
