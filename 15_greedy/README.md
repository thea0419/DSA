# Greedy

## Overview
A greedy algorithm builds a solution step by step, at each step making the choice that looks best *right now*, without reconsidering it later. Greedy algorithms are fast and simple, but they are only correct on problems that have the **greedy-choice property** (a locally optimal choice leads to a globally optimal solution) combined with optimal substructure.

Because greedy strategies are easy to state but easy to get wrong, the real skill being tested is proving correctness — typically via an **exchange argument** (show that any optimal solution can be transformed into the greedy solution without making it worse) or by showing the greedy choice never eliminates a better future option.

Interviewers ask greedy problems to see whether a candidate can both spot the pattern and justify why "obviously good" local choices don't backfire globally, as well as to contrast greedy with DP (which greedy often out-performs when applicable, since it usually needs no extra table).

## When to Use
- Sorting the input by some criterion makes an obviously-good order of processing apparent.
- A locally best choice (earliest finish time, smallest gap, largest ratio) never has to be undone.
- The problem can be solved by scanning once and tracking a running best/frontier value.
- You suspect DP would work but a simpler linear-scan invariant achieves the same optimum.

## Key Techniques
- Sort first, then make a single greedy pass.
- Track a running "reach" or "frontier" value and extend it as you scan (e.g. farthest index reachable).
- Two-pointer or two-pass greedy scans (left-to-right then right-to-left) to satisfy constraints from both directions.
- Exchange-argument proof sketch: assume an optimal solution differs from the greedy one, show swapping to match greedy doesn't make it worse.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Sort-then-scan greedy | O(n log n) | O(1) extra (O(n) if sorting copies) | Dominated by the sort; the scan itself is linear |
| Single-pass frontier tracking | O(n) | O(1) | One pass updating a running best value |
| Two-pass greedy (both directions) | O(n) | O(n) | Needs an array to combine results from both passes |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Assign Cookies | #455 | [easy_assign_cookies.py](easy_assign_cookies.py) |
| Medium | Jump Game | #55 | [medium_jump_game.py](medium_jump_game.py) |
| Hard | Candy | #135 | [hard_candy.py](hard_candy.py) |
