# Backtracking

## Overview
Backtracking is a systematic way to explore all candidate solutions to a problem by building them incrementally and abandoning ("pruning") a partial candidate as soon as it can no longer lead to a valid solution. It is essentially DFS over a decision tree of choices, where at each node you make a choice, recurse, and then undo the choice before trying the next option.

The technique shines on problems that ask for all combinations, permutations, subsets, or valid arrangements satisfying some constraint. The key discipline is the "choose, explore, un-choose" pattern: mutate shared state to make a choice, recurse into the next decision, then revert the mutation so the next branch starts clean.

Interviewers use backtracking problems to see whether a candidate can correctly manage recursive state, recognize when to prune a branch early for efficiency, and reason about exponential search spaces without gold-plating (e.g. bounding recursion depth or avoiding duplicate work).

Note: Subsets (#78) is officially labeled Medium on LeetCode; it is used here as the "easy" slot because it is the most foundational, template backtracking problem to learn the pattern from.

## When to Use
- The problem asks for "all possible combinations/permutations/subsets/arrangements".
- There is a constraint that lets you prune invalid partial solutions early (e.g. board constraints, sum limits).
- The input size is small enough that exponential exploration is acceptable (interview problems usually cap this deliberately).
- Keywords like "generate all", "find all valid", "how many ways can you arrange".

## Key Techniques
- The choose / explore / un-choose recursion template.
- Pruning branches as early as possible to avoid wasted exploration.
- Tracking visited/used state (sets, boolean arrays) to avoid reusing an element.
- Sorting input first to make duplicate-skipping or early-termination checks easy.
- Passing a mutable path/accumulator by reference and copying it only when a full solution is recorded.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Generate all subsets | O(2^n * n) | O(n) recursion depth, O(2^n * n) output | Each element is included or excluded; copying each subset costs O(n) |
| Generate combinations summing to target | O(2^n) worst case | O(target/min-candidate) recursion depth | Pruned by remaining sum, but worst case still exponential |
| N-Queens placement search | O(n!) worst case | O(n) recursion depth + O(n) board state | Each row picks a column not conflicting with previous rows |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Subsets | #78 | [easy_subsets.py](easy_subsets.py) |
| Medium | Combination Sum | #39 | [medium_combination_sum.py](medium_combination_sum.py) |
| Hard | N-Queens | #51 | [hard_n_queens.py](hard_n_queens.py) |
