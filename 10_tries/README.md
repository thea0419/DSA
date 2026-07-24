# Tries (Prefix Trees)

## Overview
A trie (prefix tree) is a tree specialized for storing strings, where each node represents a single character position and each root-to-node path spells out a prefix. Rather than storing whole strings as opaque blobs, a trie shares common prefixes between words as shared paths through the tree, so "cat" and "car" share the "ca" path and diverge only at the third character. Each node typically holds a fixed-size array or hash map of children (one per possible next character) plus a boolean flag marking whether a complete word ends at that node.

The core intuition is that prefix-based operations — "does any word start with X?", "insert this word", "does this exact word exist?" — become simple tree walks whose cost depends only on the length of the string being processed, not on how many words are stored. This is dramatically better than scanning a list of strings for prefix matches.

Interviewers ask about tries because they show up in autocomplete, spell-checkers, IP routing, and word-search-style problems, and because implementing one from scratch tests comfort with nested dictionaries/objects and recursive or iterative tree walks over string characters. Note: the "easy" slot problem in this topic (Implement Trie) is officially labeled Medium on LeetCode, but it is chosen here as the foundational, simplest trie problem to build intuition before tackling harder variants.

## When to Use
- Autocomplete, spell-check, or "starts with" prefix queries
- Word search / dictionary lookups where many words share prefixes
- Problems that need both exact-word lookup and prefix lookup efficiently
- Wildcard character matching within a fixed dictionary of words
- Searching a 2D board/grid for many dictionary words simultaneously (combine trie + DFS)

## Key Techniques
- Node structure: `children` map (char -> node) plus an `is_end_of_word` flag
- Insert/search/starts_with as simple O(L) walks down the tree, L = string length
- Marking word endings explicitly (a node being "reachable" is not the same as a full word ending there)
- Combining a trie with DFS/backtracking on a grid to prune search early (Word Search II)
- Supporting wildcard search (e.g. '.') via DFS branching over all children at that position

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Insert word | O(L) | O(L) | Walks/creates one node per character, L = word length |
| Search exact word | O(L) | O(1) | Walks down L nodes, checks the end-of-word flag |
| Search prefix (starts_with) | O(L) | O(1) | Walks down L nodes, no end-of-word check needed |
| Total trie storage | O(sum of all word lengths) | same | Shared prefixes reduce this below storing words independently, but worst case (no shared prefixes) is the sum of lengths |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Implement Trie (Prefix Tree) | #208 | [easy_implement_trie.py](easy_implement_trie.py) |
| Medium | Design Add and Search Words Data Structure | #211 | [medium_design_add_and_search_words_data_structure.py](medium_design_add_and_search_words_data_structure.py) |
| Hard | Word Search II | #212 | [hard_word_search_ii.py](hard_word_search_ii.py) |
