"""
Problem: Group Anagrams (LeetCode #49, Medium)

Description:
Given an array of strings `strs`, group the anagrams together. Two strings
are anagrams if one can be rearranged into the other using all the original
letters exactly once. Return the groups in any order.
Example: strs = ["eat","tea","tan","ate","nat","bat"] ->
[["eat","tea","ate"],["tan","nat"],["bat"]].

Approach:
Anagrams share the same multiset of characters, so sorting each string's
characters produces a canonical "signature" that is identical for all
anagrams of one another. Use a hash map keyed by this sorted-character
signature, appending each original string to the list for its signature.
At the end, the map's values are exactly the anagram groups. A brute-force
approach would compare every pair of strings for the anagram relation in
O(n^2 * k log k) time; the hashing approach reduces this to a single pass.

Time Complexity: O(n * k log k) — n strings, each sorted in O(k log k) where
k is the string's length.
Space Complexity: O(n * k) — storing all strings (and their signatures) in
the hash map.
"""

from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """Group strings that are anagrams of each other."""
    groups = defaultdict(list)

    for s in strs:
        signature = "".join(sorted(s))
        groups[signature].append(s)

    return list(groups.values())


def _normalize(groups: List[List[str]]):
    """Helper: sort groups and their contents for order-independent comparison."""
    return sorted(sorted(group) for group in groups)


if __name__ == "__main__":
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    expected = [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    assert _normalize(result) == _normalize(expected)

    assert group_anagrams([""]) == [[""]]  # edge case: single empty string
    assert _normalize(group_anagrams(["a"])) == _normalize([["a"]])  # single char

    # tricky case: identical strings should end up in the same group
    result2 = group_anagrams(["abc", "cba", "abc"])
    assert _normalize(result2) == _normalize([["abc", "cba", "abc"]])

    # no anagram relationships at all -> each string is its own group
    result3 = group_anagrams(["cat", "dog", "bird"])
    assert _normalize(result3) == _normalize([["cat"], ["dog"], ["bird"]])

    print("All tests passed.")
