# Graphs

## Overview
A graph is a set of vertices (nodes) connected by edges, which may be directed or undirected, weighted or unweighted. Graphs generalize trees (a tree is just a connected, acyclic graph) and can represent almost any relationship: maps, networks, dependencies, state spaces, or grids. In interview problems, graphs are frequently given implicitly as a 2D grid (where cells are nodes and adjacency is up/down/left/right) or explicitly as an adjacency list/matrix or an edge list.

The core intuition is that exploring a graph means systematically visiting reachable nodes while never revisiting a node twice, which requires tracking a `visited` set. Depth-first search (DFS) dives as deep as possible before backtracking and is well suited to connectivity/component questions, while breadth-first search (BFS) explores level by level and is the go-to for shortest-path problems on unweighted graphs.

Interviewers ask about graphs because they test whether a candidate can model an ambiguous real-world problem (grids, relationships, dependencies) as vertices and edges, choose the right traversal for the question being asked (reachability vs. shortest path vs. cycle detection), and manage state (visited sets, queues, recursion) correctly to avoid infinite loops or wrong answers.

## When to Use
- The problem involves a grid, map, or network of connections
- You need to find connected components, or whether two nodes are reachable from each other
- You need the shortest path or minimum number of steps in an unweighted graph (BFS)
- You need to detect cycles, or perform a topological sort of dependencies
- Problems phrased as "islands", "regions", "provinces", "clusters", or "friend circles"

## Key Techniques
- DFS (recursive or with an explicit stack) for connectivity, flood-fill style problems
- BFS with a queue for shortest path / minimum steps in unweighted graphs
- Tracking a `visited` set (or mutating the grid in place) to avoid revisiting nodes
- Building an adjacency list from edges or grid neighbors before traversal
- Multi-source BFS when several starting points expand simultaneously

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| DFS / BFS traversal | O(V + E) | O(V) | Every vertex and edge is processed once; visited set / queue holds up to V nodes |
| Grid traversal (m x n) | O(m*n) | O(m*n) | Each cell visited once; recursion/queue can hold up to all cells |
| Build adjacency list | O(V + E) | O(V + E) | One pass over edges, storing each edge in both directions (undirected) |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Flood Fill | #733 | [easy_flood_fill.py](easy_flood_fill.py) |
| Medium | Number of Islands | #200 | [medium_number_of_islands.py](medium_number_of_islands.py) |
| Hard | Word Ladder | #127 | [hard_word_ladder.py](hard_word_ladder.py) |
