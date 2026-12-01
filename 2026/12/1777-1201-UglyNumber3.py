"""
Leetcode
2026-12-01
1201. Ugly Number III
Medium

An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.

 

Example 1:

Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.

Example 2:

Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.

Example 3:

Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.

 

Constraints:

    1 <= n, a, b, c <= 10^9
    1 <= a * b * c <= 10^18
    It is guaranteed that the result will be in range [1, 2 * 10^9].


Hint 1
Write a function f(k) to determine how many ugly numbers smaller than k. As f(k) is non-decreasing, try binary search.
Hint 2
Find all ugly numbers in [1, LCM(a, b, c)] (LCM is Least Common Multiple). Use inclusion-exclusion principle to expand the result.
"""


import math


class Solution:
    """
    leetcode solution: Binary Search + Inclusion-Exclusion Principle
    Runtime 1ms Beats 30.93%
    Memory 19.26MB Beats 70.10%
    """

    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute four LCMs so each evaluation of f(x) takes O(1) time.
        lab = math.lcm(a, b)
        lac = math.lcm(a, c)
        lbc = math.lcm(b, c)
        labc = math.lcm(lab, c)

        # Inclusion-exclusion: count the ugly numbers in [1, x].
        def countUgly(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // lab
                - x // lac
                - x // lbc
                + x // labc
            )

        # Binary search for the smallest x with f(x) >= n, the n-th ugly number.
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if countUgly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
