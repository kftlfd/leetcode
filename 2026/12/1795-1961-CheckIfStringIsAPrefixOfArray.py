"""
Leetcode
2026-12-19
1961. Check If String Is a Prefix of Array
Easy

Given a string s and an array of strings words, determine whether s is a prefix string of words.

A string s is a prefix string of words if s can be made by concatenating the first k strings in words for some positive k no larger than words.length.

Return true if s is a prefix string of words, or false otherwise.

 

Example 1:

Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.

Example 2:

Input: s = "iloveleetcode", words = ["apples","i","love","leetcode"]
Output: false
Explanation:
It is impossible to make s using a prefix of arr.

 

Constraints:

    1 <= words.length <= 100
    1 <= words[i].length <= 20
    1 <= s.length <= 1000
    words[i] and s consist of only lowercase English letters.


Hint 1
There are only words.length prefix strings.
Hint 2
Create all of them and see if s is one of them.
"""


class Solution:
    """
    Runtime 0ms Beats 100.00%
    Memory 18.98MB Beats 96.52%
    """

    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s_i, s_n = 0, len(s)
        for word in words:
            w_n = len(word)
            if w_n > s_n - s_i or s[s_i:s_i+w_n] != word:
                return False
            s_i += w_n
            if s_i == s_n:
                return True
        return False


class Solution1:
    """
    leetcode solution: Character-by-Character Comparison
    Runtime 0ms Beats 100.00%
    Memory 19.18MB Beats 57.39%
    """

    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)
        for word in words:
            for ch in word:
                if i < n and ch == s[i]:
                    i += 1
                else:
                    # s ended early or the current character does not match
                    return False
            if i == n:
                # The prefix condition is satisfied
                return True
        # s still has characters left after all words have been traversed
        return False
