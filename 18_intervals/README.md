# Intervals

## Overview
Interval problems represent data as ranges — typically `[start, end]` pairs — and ask questions about overlap, merging, scheduling, or coverage. The near-universal first move is to **sort the intervals by start time** (sometimes by end time), because once sorted, overlap detection and merging become simple linear scans instead of pairwise O(n^2) comparisons.

Beyond simple merging, harder interval problems track a "coverage count" as intervals begin and end — this is where sweep-line algorithms and heaps come in: process interval boundaries in sorted order as events, and maintain a running count or a max-heap of currently-active interval endpoints to answer questions like "how many meetings are happening at once" or "what does the skyline look like".

Interviewers ask interval questions to test whether a candidate recognizes when sorting unlocks an easy linear scan, and whether they can generalize from simple pairwise overlap checks to full sweep-line reasoning with a heap for harder variants.

Note: Meeting Rooms (#252) is a paywalled/premium LeetCode problem; the problem statement used here ("given an array of meeting time intervals, determine if a person could attend all meetings") is the well-known public description of that problem.

## When to Use
- The input is a list of `[start, end]` ranges and the question involves overlap, merging, or counting simultaneous ranges.
- Keywords like "meetings", "intervals", "schedule", "can attend", "minimum rooms/resources needed".
- The problem asks for the union or intersection of a set of ranges.
- A skyline/silhouette/coverage shape must be derived from a set of overlapping ranges (sweep-line + heap territory).

## Key Techniques
- Sort intervals by start (or end) time before doing anything else.
- Merge adjacent/overlapping intervals with a single linear scan, comparing the current interval's start to the last merged interval's end.
- Sweep-line: turn each interval into two "events" (start, end) and process them in sorted order to track how many intervals are active.
- Max-heap of active end times (or active heights) to answer "what's true right now" queries during a sweep.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Check any interval overlap (Meeting Rooms style) | O(n log n) | O(1) extra (O(n) for sort) | Sort by start, then compare each interval's start to the previous end |
| Merge overlapping intervals | O(n log n) | O(n) | Sort dominates; output can be as large as input |
| Sweep-line with heap (Skyline) | O(n log n) | O(n) | Each of the 2n events processed with O(log n) heap operations |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Meeting Rooms | #252 | [easy_meeting_rooms.py](easy_meeting_rooms.py) |
| Medium | Merge Intervals | #56 | [medium_merge_intervals.py](medium_merge_intervals.py) |
| Hard | The Skyline Problem | #218 | [hard_skyline_problem.py](hard_skyline_problem.py) |
