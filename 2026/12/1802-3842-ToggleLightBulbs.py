"""
Leetcode
2026-12-26
3842. Toggle Light Bulbs
Easy

You are given an array bulbs of integers between 1 and 100.

There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.

For each element bulbs[i] in the array bulbs:

    If the bulbs[i]th light bulb is currently off, switch it on.
    Otherwise, switch it off.

Return the list of integers denoting the light bulbs that are on in the end, sorted in ascending order. If no bulb is on, return an empty list.


Example 1:
Input: bulbs = [10,30,20,10]
Output: [20,30]
Explanation:
    The bulbs[0] = 10th light bulb is currently off. We switch it on.
    The bulbs[1] = 30th light bulb is currently off. We switch it on.
    The bulbs[2] = 20th light bulb is currently off. We switch it on.
    The bulbs[3] = 10th light bulb is currently on. We switch it off.
    In the end, the 20th and the 30th light bulbs are on.

Example 2:
Input: bulbs = [100,100]
Output: []
Explanation:
    The bulbs[0] = 100th light bulb is currently off. We switch it on.
    The bulbs[1] = 100th light bulb is currently on. We switch it off.
    In the end, no light bulb is on.


Constraints:
    1 <= bulbs.length <= 100
    1 <= bulbs[i] <= 100
"""


class Solution:
    """
    Runtime 3ms Beats 76.58%
    Memory 19.16MB Beats 65.57%
    """

    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulb_on = [0] * 101
        for bulb in bulbs:
            bulb_on[bulb] ^= 1
        return [i for i, b in enumerate(bulb_on) if b]


class Solution2:
    """
    leetcode solution 2: Counting State Changes per Bulb
    Runtime 2ms Beats 92.27%
    Memory 19.26MB Beats 35.13%
    """

    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        cnt = 1
        n = len(bulbs)
        ans = []
        bulbs.sort()
        for i in range(n - 1):
            if bulbs[i + 1] == bulbs[i]:
                cnt += 1
            else:
                if cnt & 1:
                    ans.append(bulbs[i])
                cnt = 1
        if cnt & 1:
            ans.append(bulbs[n - 1])
        return ans
