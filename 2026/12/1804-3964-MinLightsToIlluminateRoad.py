"""
Leetcode
2026-12-28
3964. Minimum Lights to Illuminate a Road
Medium

You are given an integer array lights of length n, representing positions 0 through n - 1 on a road.

For each position i:

    If lights[i] = v, where v > 0, there is a working bulb at position i that illuminates every position from max(0, i - v) to min(n - 1, i + v), inclusive.
    If lights[i] = 0, there is no working bulb at position i.

A position is visible if it is illuminated by at least one working bulb.

You may install additional bulbs at any positions. Each additional bulb installed at position j illuminates positions from max(0, j - 1) to min(n - 1, j + 1), inclusive.

Return the minimum number of additional bulbs required to make every position on the road visible.


Example 1:
Input: lights = [0,0,0,0]
Output: 2
Explanation:
One optimal placement is:
    Install an additional bulb at position 1, illuminating positions [0, 1, 2].
    Install an additional bulb at position 3, illuminating positions [2, 3].
Therefore, the minimum number of additional bulbs required is 2.

Example 2:
Input: lights = [0,0,0,2,0]
Output: 1
Explanation:
    Since lights[3] = 2, the working bulb at position 3 illuminates positions [1, 2, 3, 4].
    Installing an additional bulb at position 1 illuminates positions [0, 1, 2], making every position visible.
    Therefore, the minimum number of additional bulbs required is 1.


Constraints:
    1 <= n == lights.length <= 10^5
    0 <= lights[i] <= n


Hint 1
First mark all positions already visible from the existing working bulbs.
Hint 2
Then scan the road from left to right. Whenever you find the first invisible position i, install a new bulb as far right as possible while still covering i.
Hint 3
Since each additional bulb covers distance 1, the best position is usually i + 1, unless it goes out of bounds. After placing it, skip all positions it covers.
"""


from math import ceil


class Solution:
    """
    Runtime 381ms Beats 11.60%
    Memory 31.29MB Beats 67.86%
    """

    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        cur = 0
        for i in range(n):
            if lights[i] == 0 and cur > 0:
                lights[i] = -1
            cur = max(0, cur - 1, lights[i])

        streak = 0
        ans = 0

        cur = 0
        for i in range(n - 1, -1, -1):
            if lights[i] == 0 and cur > 0:
                lights[i] = -1
            cur = max(0, cur - 1, lights[i])

            if lights[i] == 0:
                streak += 1
            elif streak > 0:
                ans += ceil(streak / 3)
                streak = 0

        if streak > 0:
            ans += ceil(streak / 3)

        return ans


class Solution1:
    """
    leetcode solution: Difference Array + Greedy
    Runtime 227ms Beats 74.11%
    Memory 31.31MB Beats 49.11%
    """

    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        diff[n] += 1

        is_lit = 0
        seg_len = 0
        ans = 0
        for d in diff:
            is_lit += d

            if is_lit > 0:
                ans += (seg_len + 2) // 3
                seg_len = 0
            else:
                seg_len += 1

        return ans
