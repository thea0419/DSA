"""
Problem: Daily Temperatures (LeetCode #739, Medium)

Description:
Given an array `temperatures` where `temperatures[i]` is the temperature on
day i, return an array `answer` such that `answer[i]` is the number of days
you have to wait after day i to get a warmer temperature. If there is no
future day with a warmer temperature, `answer[i] = 0`.
Example: temperatures = [73,74,75,71,69,72,76,73] ->
[1,1,4,2,1,1,0,0].

Approach:
Use a monotonic (decreasing) stack of indices whose temperatures we haven't
yet found a warmer future day for. Scan left to right: while the current
temperature is warmer than the temperature at the index on top of the
stack, pop that index and record the distance (`current_index - popped_index`)
as its answer, since we just found its next warmer day. Push the current
index onto the stack afterward. Any indices left on the stack at the end
never find a warmer day, so their answer stays 0 (the array is
pre-initialized to zeros). This avoids the brute-force O(n^2) approach of
scanning forward from every index to find its next warmer day.

Time Complexity: O(n) — each index is pushed and popped from the stack at
most once.
Space Complexity: O(n) — the stack can hold up to n indices in the worst
case (strictly decreasing temperatures).
"""

from typing import List


def daily_temperatures(temperatures: List[int]) -> List[int]:
    """Return days to wait until a warmer temperature for each day."""
    answer = [0] * len(temperatures)
    stack = []  # indices with temperatures awaiting a warmer future day

    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev_index = stack.pop()
            answer[prev_index] = i - prev_index
        stack.append(i)

    return answer


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]  # strictly increasing
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([]) == []  # edge case: empty input
    assert daily_temperatures([50]) == [0]  # edge case: single day
    assert daily_temperatures([90, 80, 70, 60]) == [0, 0, 0, 0]  # strictly decreasing
    assert daily_temperatures([70, 70, 70]) == [0, 0, 0]  # equal temps never "warmer"
    print("All tests passed.")
