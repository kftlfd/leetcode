"""
Leetcode
2027-01-02
1796. Second Largest Digit in a String
Easy

Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.


Example 1:
Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.

Example 2:
Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 


Constraints:
    1 <= s.length <= 500
    s consists of only lowercase English letters and digits.
"""


class Solution:
    """
    Runtime 4ms Beats 32.19%
    Memory 19.80MB Beats 17.16%
    """

    def secondHighest(self, s: str) -> int:
        nums = set(int(c) for c in s if c.isdigit())
        if len(nums) < 2:
            return -1
        return sorted(nums, reverse=True)[1]


class Solution1:
    """
    leetcode solution: Direct Traversal
    Runtime 3ms Beats 61.28%
    Memory 19.24MB Beats 47.30%
    """

    def secondHighest(self, s: str) -> int:
        first = second = -1
        for c in s:
            if c.isdigit():
                num = int(c)
                if num > first:
                    second = first
                    first = num
                elif second < num < first:
                    second = num
        return second
