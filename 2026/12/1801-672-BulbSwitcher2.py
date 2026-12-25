"""
Leetcode
2026-12-25
672. Bulb Switcher II
Medium

There is a room with n bulbs labeled from 1 to n that all are turned on initially, and four buttons on the wall. Each of the four buttons has a different functionality where:

    Button 1: Flips the status of all the bulbs.
    Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
    Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
    Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).

You must make exactly presses button presses in total. For each press, you may pick any of the four buttons to press.

Given the two integers n and presses, return the number of different possible statuses after performing all presses button presses.


Example 1:
Input: n = 1, presses = 1
Output: 2
Explanation: Status can be:
- [off] by pressing button 1
- [on] by pressing button 2

Example 2:
Input: n = 2, presses = 1
Output: 3
Explanation: Status can be:
- [off, off] by pressing button 1
- [on, off] by pressing button 2
- [off, on] by pressing button 3

Example 3:
Input: n = 3, presses = 1
Output: 4
Explanation: Status can be:
- [off, off, off] by pressing button 1
- [on, off, on] by pressing button 2
- [off, on, off] by pressing button 3
- [off, on, on] by pressing button 4


Constraints:
    1 <= n <= 1000
    0 <= presses <= 1000
"""


from itertools import product


class Solution1:
    """
    leetcode solution 1: Reduce Search Space
    Runtime 0ms Beats 100.00%
    Memory 19.10MB Beats 85.33%
    """

    def flipLights(self, n: int, presses: int) -> int:
        # The first 6 lights uniquely determine the rest of the lights.
        # This is because every operation that modifies the x-th light
        # also modifies the (x+6)-th light.
        #
        # Also, operations commute: doing operation A followed by B is
        # the same as doing operation B followed by A. So we can assume
        # we do all the operations in order.
        #
        # Finally, doing the same operation twice in a row is the same
        # as doing nothing. So we only need to consider whether each
        # operation was done 0 or 1 times.

        seen = set()
        for cand in product((0, 1), repeat=4):
            if sum(cand) % 2 == presses % 2 and sum(cand) <= presses:
                A = []
                for i in range(min(n, 3)):
                    light = 1
                    light ^= cand[0]
                    light ^= cand[1] and i % 2
                    light ^= cand[2] and i % 2 == 0
                    light ^= cand[3] and i % 3 == 0
                    A.append(light)
                seen.add(tuple(A))

        return len(seen)


class Solution2:
    """
    leetcode solution 2: Mathematical
    Runtime 0ms Beats 100.00%
    Memory 19.03MB Beats 85.33%
    """

    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)
        if presses == 0:
            return 1
        if presses == 1:
            return [2, 3, 4][n-1]
        if presses == 2:
            return [2, 4, 7][n-1]
        return [2, 4, 8][n-1]
