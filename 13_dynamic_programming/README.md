# Dynamic Programming

## Overview
Dynamic programming (DP) solves problems by breaking them into overlapping subproblems and reusing previously computed results instead of recomputing them. It applies when a problem exhibits **optimal substructure** (an optimal solution can be built from optimal solutions to subproblems) and **overlapping subproblems** (the same subproblem recurs many times in a naive recursive solution).

The core workflow is: define a state (what does a subproblem represent?), find a recurrence (how does a state relate to smaller states?), pick a base case, and decide whether to implement it top-down with memoization or bottom-up with tabulation. Space can often be optimized afterward by noticing that only the last one or two rows/states are needed.

Interviewers ask DP questions because they test whether a candidate can decompose a problem correctly, spot redundant computation, and reason precisely about state — skills that generalize well beyond any single problem.

## When to Use
- The problem asks for a **minimum/maximum**, **count of ways**, or **yes/no reachability** over a sequence of choices.
- A brute-force recursive solution would have exponential time due to repeated subproblems.
- The problem can be described as "choose or skip" / "take from this or that" at each step.
- Keywords like "number of ways", "minimum cost to reach", "longest/shortest subsequence", "can you partition".

## Key Techniques
- Top-down memoization with a dict/array cache on recursive calls.
- Bottom-up tabulation building a table from base cases upward.
- 1D vs 2D state tables depending on how many parameters define a subproblem.
- Rolling-array space optimization when only the previous row is needed.
- Reconstructing the actual solution (not just the optimal value) by backtracking through the DP table.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Memoized recursion | O(states × transition) | O(states) | Each state computed once, cached; call stack adds recursion depth |
| Tabulation | O(states × transition) | O(states) (often reducible to O(1) or O(n)) | Fill table iteratively; can drop old rows once unused |
| Naive recursion (no memo) | O(exponential) | O(depth) | Same subproblems recomputed repeatedly |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Climbing Stairs | #70 | [easy_climbing_stairs.py](easy_climbing_stairs.py) |
| Medium | Coin Change | #322 | [medium_coin_change.py](medium_coin_change.py) |
| Hard | Edit Distance | #72 | [hard_edit_distance.py](hard_edit_distance.py) |
