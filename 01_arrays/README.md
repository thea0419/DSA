# Arrays

## Overview
Arrays are contiguous blocks of memory that store elements of the same type, indexed by position. They are the most fundamental data structure in interviews because so many other structures (strings, matrices, hash tables' backing storage, heaps) are built on top of them. The core intuition interviewers are probing for is whether you can reason about a linear sequence of values efficiently — often by making a single pass, using extra space cleverly (prefix/suffix products, running sums), or manipulating the array in place.

Because arrays support O(1) random access by index, most array problems revolve around finding a way to avoid nested loops (O(n²)) by trading a second pass or a small amount of auxiliary state for a single O(n) pass. Patterns like prefix sums, Kadane's algorithm, and two-pointer scans all exploit this index-addressable structure.

Array problems are a staple of interviews because they test whether a candidate can spot redundant work, reason about invariants across a loop, and handle edge cases (empty arrays, single elements, all-negative or all-same values) cleanly.

## When to Use
- The problem gives you a fixed-size or dynamic list of numbers and asks for a subarray, subsequence, or aggregate property.
- Phrases like "contiguous subarray", "maximum/minimum profit", "product/sum except self", "in-place", or "without extra space".
- You need O(1) random access to elements by index.
- The problem can be solved by tracking a running min/max/sum while scanning left to right (or right to left).

## Key Techniques
- Prefix sums / prefix and suffix products to answer range queries in O(1) after O(n) preprocessing.
- Kadane's algorithm for max/min subarray-style problems (track "best ending here" vs. "best overall").
- Two-pointer / sliding window scans for contiguous-range problems.
- Monotonic stacks for "next greater/smaller" or area-under-histogram style problems.
- In-place swapping to achieve O(1) extra space when the output can overwrite the input.

## Big O
| Operation | Time | Space | Reason |
|---|---|---|---|
| Index access | O(1) | O(1) | Direct memory offset calculation |
| Append (amortized) | O(1) | O(1) | Dynamic array doubles capacity occasionally |
| Insert/delete at arbitrary index | O(n) | O(1) | Requires shifting subsequent elements |
| Linear scan (single pass) | O(n) | O(1) | Visit each element once |
| Prefix sum / product build | O(n) | O(n) | One pass to build, then O(1) per query |

## Problems in This Topic
| Difficulty | Problem | LeetCode # | File |
|---|---|---|---|
| Easy | Best Time to Buy and Sell Stock | #121 | [easy_best_time_to_buy_and_sell_stock.py](easy_best_time_to_buy_and_sell_stock.py) |
| Medium | Product of Array Except Self | #238 | [medium_product_of_array_except_self.py](medium_product_of_array_except_self.py) |
| Hard | Trapping Rain Water | #42 | [hard_trapping_rain_water.py](hard_trapping_rain_water.py) |
