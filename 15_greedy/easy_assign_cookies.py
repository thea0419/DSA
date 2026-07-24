"""
Problem: Assign Cookies (LeetCode #455, Easy)

Description:
You are a parent trying to give cookies to children to make them content.
Each child i has a greed factor g[i] — the minimum size cookie that will
content that child. Each cookie j has a size s[j]. A child is content if
assigned a cookie of size >= their greed factor, and each cookie can
satisfy at most one child. Return the maximum number of content children.
For example, g = [1, 2, 3], s = [1, 1] -> 1 (only one small cookie, content
one child with greed factor 1).

Approach:
Sort both children's greed factors and cookie sizes ascending. Use two
pointers: try to satisfy the least-greedy unsatisfied child with the
smallest available cookie that is big enough. If the current smallest
cookie satisfies the current least-greedy child, count it and advance both
pointers; otherwise the cookie is too small for anyone remaining (since
children are sorted ascending too), so discard it and advance only the
cookie pointer. This greedy choice is optimal by an exchange argument: for
the least-greedy child, using the smallest sufficient cookie can only help
future children more (using a bigger cookie removes a cookie that a
greedier child might need instead), so it never hurts to give the least
picky child the smallest cookie that satisfies them.

Time Complexity: O(n log n + m log m) — dominated by sorting both arrays.
Space Complexity: O(1) extra — two-pointer scan (ignoring sort space).
"""

from typing import List, Optional


def find_content_children(g: List[int], s: List[int]) -> int:
    """Return the maximum number of children that can be made content with the given cookies."""
    g.sort()
    s.sort()
    child = 0
    cookie = 0
    content = 0
    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:
            content += 1
            child += 1
            cookie += 1
        else:
            cookie += 1  # this cookie is too small for even the least-greedy remaining child
    return content


if __name__ == "__main__":
    assert find_content_children([1, 2, 3], [1, 1]) == 1
    assert find_content_children([1, 2], [1, 2, 3]) == 2
    assert find_content_children([], [1, 2, 3]) == 0  # edge case: no children
    assert find_content_children([1, 2, 3], []) == 0  # edge case: no cookies
    assert find_content_children([10, 9, 8, 7], [5, 6, 7, 8]) == 2  # tricky: only largest 2 satisfiable
    print("All tests passed.")
