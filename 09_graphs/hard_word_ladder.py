"""
Problem: Word Ladder (LeetCode #127, Hard)

Description:
Given a `begin_word`, an `end_word`, and a `word_list` of allowed
intermediate words, find the length of the shortest transformation sequence
from `begin_word` to `end_word`, changing exactly one letter at a time,
where every intermediate word must exist in `word_list`. Return 0 if no such
sequence exists. `end_word` must be in `word_list` to be reachable. Example:
begin_word = "hit", end_word = "cog",
word_list = ["hot","dot","dog","lot","log","cog"] -> shortest sequence is
"hit"->"hot"->"dot"->"dog"->"cog", length 5 (counting both endpoints).

Approach:
Model each word as a node and connect two words with an edge if they differ
by exactly one letter; the answer is the shortest path length (in nodes)
from begin_word to end_word in this unweighted graph, which is exactly what
BFS computes level by level. Rather than comparing every pair of words
(O(n^2 * L)) to build explicit edges, generate neighbors on the fly: for
each position in the current word, try substituting every letter a-z and
check membership in a word set (O(1) average). This "wildcard generation"
trick avoids ever materializing the full graph. Track the transformation
length via the BFS level counter, starting at 1 for begin_word.

Time Complexity: O(n * L^2) where n = number of words and L = word length — each BFS-dequeued word tries L positions x 26 letters, each producing an O(L) string.
Space Complexity: O(n * L) — the word set and BFS queue/visited set store up to n words of length L.
"""

import string
from collections import deque
from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    """Return the length of the shortest transformation sequence, or 0 if none exists."""
    word_set = set(word_list)
    if end_word not in word_set:
        return 0

    queue = deque([(begin_word, 1)])
    visited = {begin_word}

    while queue:
        word, length = queue.popleft()
        if word == end_word:
            return length

        for i in range(len(word)):
            for letter in string.ascii_lowercase:
                if letter == word[i]:
                    continue
                candidate = word[:i] + letter + word[i + 1:]
                if candidate in word_set and candidate not in visited:
                    visited.add(candidate)
                    queue.append((candidate, length + 1))

    return 0


if __name__ == "__main__":
    # Normal case.
    assert ladder_length(
        "hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]
    ) == 5

    # Edge case: end_word not in word_list -> unreachable.
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0

    # Edge case: begin_word transforms directly to end_word (one-letter diff).
    assert ladder_length("hit", "hot", ["hot"]) == 2

    # Tricky case: begin_word equals end_word is not a valid LeetCode input in
    # practice, but a same-length adjacent word that requires branching paths
    # (multiple equally short routes) should still find the shortest one.
    assert ladder_length(
        "cat", "cog", ["cot", "cog", "cag"]
    ) == 3  # cat -> cat with 1 change -> cog isn't direct; cat->cot->cog or cat->cag->cog

    print("All tests passed.")
