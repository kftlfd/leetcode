"""
Leetcode
2026-12-21
2060. Check if an Original String Exists Given Two Encoded Strings
Hard

An original string, consisting of lowercase English letters, can be encoded by the following steps:

    Arbitrarily split it into a sequence of some number of non-empty substrings.
    Arbitrarily choose some elements (possibly none) of the sequence, and replace each with its length (as a numeric string).
    Concatenate the sequence as the encoded string.

For example, one way to encode an original string "abcdefghijklmnop" might be:

    Split it as a sequence: ["ab", "cdefghijklmn", "o", "p"].
    Choose the second and third elements to be replaced by their lengths, respectively. The sequence becomes ["ab", "12", "1", "p"].
    Concatenate the elements of the sequence to get the encoded string: "ab121p".

Given two encoded strings s1 and s2, consisting of lowercase English letters and digits 1-9 (inclusive), return true if there exists an original string that could be encoded as both s1 and s2. Otherwise, return false.

Note: The test cases are generated such that the number of consecutive digits in s1 and s2 does not exceed 3.

 

Example 1:

Input: s1 = "internationalization", s2 = "i18n"
Output: true
Explanation: It is possible that "internationalization" was the original string.
- "internationalization" 
  -> Split:       ["internationalization"]
  -> Do not replace any element
  -> Concatenate:  "internationalization", which is s1.
- "internationalization"
  -> Split:       ["i", "nternationalizatio", "n"]
  -> Replace:     ["i", "18",                 "n"]
  -> Concatenate:  "i18n", which is s2

Example 2:

Input: s1 = "l123e", s2 = "44"
Output: true
Explanation: It is possible that "leetcode" was the original string.
- "leetcode" 
  -> Split:      ["l", "e", "et", "cod", "e"]
  -> Replace:    ["l", "1", "2",  "3",   "e"]
  -> Concatenate: "l123e", which is s1.
- "leetcode" 
  -> Split:      ["leet", "code"]
  -> Replace:    ["4",    "4"]
  -> Concatenate: "44", which is s2.

Example 3:

Input: s1 = "a5b", s2 = "c5b"
Output: false
Explanation: It is impossible.
- The original string encoded as s1 must start with the letter 'a'.
- The original string encoded as s2 must start with the letter 'c'.

 

Constraints:

    1 <= s1.length, s2.length <= 40
    s1 and s2 consist of digits 1-9 (inclusive), and lowercase English letters only.
    The number of consecutive digits in s1 and s2 does not exceed 3.


Hint 1
For s1 and s2, divide each into a sequence of single alphabet strings and digital strings. The problem now becomes comparing if two sequences are equal.
Hint 2
A single alphabet string has no variation, but a digital string has variations. For example: "124" can be interpreted as 1+2+4, 12+4, 1+24, and 124 wildcard characters.
Hint 3
There are four kinds of comparisons: a single alphabet vs another; a single alphabet vs a number, a number vs a single alphabet, and a number vs another number. In the case of a number vs another (a single alphabet or a number), can you decrease the number by the min length of both?
Hint 4
There is a recurrence relation in the search which ends when either a single alphabet != another, or one sequence ran out, or both sequences ran out.
"""


from functools import cache


class Solution:
    """
    leetcode solution: Dynamic Programming
    Runtime 503ms Beats 39.52%
    Memory 26.11MB Beats 36.76%
    """

    def possiblyEquals(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, which: int, rest: int) -> bool:
            if which == 0:
                if j == n:
                    return i == m and rest == 0
                elif s2[j].isalpha():
                    if rest == 0 and i != m and s1[i].isalpha():
                        return (
                            dfs(i + 1, j + 1, 0,
                                0) if s1[i] == s2[j] else False
                        )
                    else:
                        return (
                            dfs(i, j + 1, 0, rest - 1)
                            if rest >= 1
                            else dfs(i, j + 1, 1, 1)
                        )
                else:
                    x, k = 0, j
                    while k < n and s2[k].isdigit():
                        x = x * 10 + int(s2[k])
                        if (rest >= x and dfs(i, k + 1, 0, rest - x)) or (
                            rest < x and dfs(i, k + 1, 1, x - rest)
                        ):
                            return True
                        k += 1
                    return False
            else:
                if i == m:
                    return j == n and rest == 0
                elif s1[i].isalpha():
                    if rest == 0 and j != n and s2[j].isalpha():
                        return (
                            dfs(i + 1, j + 1, 0,
                                0) if s1[i] == s2[j] else False
                        )
                    else:
                        return (
                            dfs(i + 1, j, 1, rest - 1)
                            if rest >= 1
                            else dfs(i + 1, j, 0, 1)
                        )
                else:
                    x, k = 0, i
                    while k < m and s1[k].isdigit():
                        x = x * 10 + int(s1[k])
                        if (rest >= x and dfs(k + 1, j, 1, rest - x)) or (
                            rest < x and dfs(k + 1, j, 0, x - rest)
                        ):
                            return True
                        k += 1
                    return False

        ans = dfs(0, 0, 0, 0)
        dfs.cache_clear()
        return ans
