"""
Leetcode
2026-12-11
3983. Subsequence After One Replacement
Medium

You are given two strings s and t consisting of lowercase English letters.

You may choose at most one index in s and replace the character at that index with any lowercase English letter.

Return true if it is possible to make s a subsequence of t; otherwise, return false.

 

Example 1:
Input: s = "cat", t = "chat"
Output: true
Explanation:
    Replace s[1] from 'a' to 'h'. The resulting string is "cht".
    "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

Example 2:
Input: s = "plane", t = "apple"
Output: false
Explanation:
    The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
    Even after replacing any one character in s, it is impossible to make s a subsequence of t.

 

Constraints:
    1 <= s.length, t.length <= 10^5
    s and t consist only of lowercase English letters.


Hint 1
If s.length > t.length, the answer is false.
Hint 2
First check whether s is already a subsequence of t.
Hint 3
For each index i in s, compute the earliest position in t after matching s[0..i-1], and the latest position in t before matching s[i+1..s.length - 1].
Hint 4
Try each index i of s as the character to replace. The characters before i and after i must still be matchable in order inside t, with at least one unused position between them for the replaced character.
"""


class Solution1:
    """
    leetcode solution 1: Dynamic Programming + Traversing the Source String
    Runtime 149ms Beats 88.62%
    Memory 19.92MB Beats 95.93%
    """

    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(t)
        if len(s) > m:
            return False

        a = -1
        b = -1

        for ch in s:
            nb = t.find(ch, b + 1)
            b = min(a + 1, m if nb == -1 else nb)

            na = t.find(ch, a + 1)
            a = m if na == -1 else na

            if b >= m:
                return False

        return True


class Solution2:
    """
    leetcode solution 2: Dynamic Programming + Traversing the Target String
    Runtime 153ms Beats 86.99%
    Memory 20.06MB Beats 85.37%
    """

    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t):
            return False

        a = 0
        b = 0

        for ch in t:
            b = max(a + 1, b + 1 if b < n and ch == s[b] else b)

            if a < n and ch == s[a]:
                a += 1

        return b >= n


class Solution3:
    """
    leetcode solution 3: Prefix and Suffix Decomposition
    Runtime 185ms Beats 82.11%
    Memory 24.04MB Beats 52.85%
    """

    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, 0, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        pre = -1
        for i in range(n):
            if suf[i + 1] - pre >= 2:
                return True
            pre += 1
            while pre < m and t[pre] != s[i]:
                pre += 1
            if pre >= m:
                break

        return False
