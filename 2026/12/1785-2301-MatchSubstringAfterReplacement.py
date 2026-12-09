"""
Leetcode
2026-12-09
2301. Match Substring After Replacement
Hard

You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:

    Replace a character oldi of sub with newi.

Each character in sub cannot be replaced more than once.

Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.

A substring is a contiguous non-empty sequence of characters within a string.

 

Example 1:
Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.

Example 2:
Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
Output: false
Explanation: The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace '0' with 'o'.

Example 3:
Input: s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
Output: true
Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub with 'b'.
Now sub = "l33tb" is a substring of s, so we return true.

 

Constraints:

    1 <= sub.length <= s.length <= 5000
    0 <= mappings.length <= 1000
    mappings[i].length == 2
    oldi != newi
    s and sub consist of uppercase and lowercase English letters and digits.
    oldi and newi are either uppercase or lowercase English letters or digits.


Hint 1
Enumerate all substrings of s with the same length as sub, and compare each substring to sub for equality.
Hint 2
How can you quickly tell if a character of s can result from replacing the corresponding character in sub?
"""


from collections import defaultdict


class Solution1:
    """
    leetcode solution 1: Hash Table Preprocessing + Brute Force
    Runtime 2185ms Beats 27.00%
    Memory 19.46MB Beats 85.00%
    """

    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        mapping = defaultdict(set)
        for p in mappings:
            mapping[p[0]].add(p[1])
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mapping[sub[j]]:
                    break
                if j == m - 1:
                    return True
        return False


class Solution2:
    """
    leetcode solution 2: Bit Manipulation + Brute Force
    Time Limit Exceeded 106 / 117 testcases passed
    """

    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        def idx(c):
            if '0' <= c <= '9':
                return ord(c) - ord('0')
            if 'A' <= c <= 'Z':
                return ord(c) - ord('A') + 10
            return ord(c) - ord('a') + 36

        n, m = len(s), len(sub)
        allowed = [1 << i for i in range(62)]

        for a, b in mappings:
            allowed[idx(a)] |= 1 << idx(b)

        for i in range(n - m + 1):
            for j in range(m):
                if not (allowed[idx(sub[j])] & (1 << idx(s[i + j]))):
                    break
                if j == m - 1:
                    return True

        return False
