"""
Leetcode
2026-12-05
3561. Resulting String After Adjacent Removals
Medium

You are given a string s consisting of lowercase English letters.

You must repeatedly perform the following operation while the string s has at least two consecutive characters:

    Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
    Shift the remaining characters to the left to fill the gap.

Return the resulting string after no more operations can be performed.

Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.

 

Example 1:
Input: s = "abc"
Output: "c"
Explanation:
    Remove "ab" from the string, leaving "c" as the remaining string.
    No further operations are possible. Thus, the resulting string after all possible removals is "c".

Example 2:
Input: s = "adcb"
Output: ""
Explanation:
    Remove "dc" from the string, leaving "ab" as the remaining string.
    Remove "ab" from the string, leaving "" as the remaining string.
    No further operations are possible. Thus, the resulting string after all possible removals is "".

Example 3:
Input: s = "zadb"
Output: "db"
Explanation:
    Remove "za" from the string, leaving "db" as the remaining string.
    No further operations are possible. Thus, the resulting string after all possible removals is "db".

 
Constraints:
    1 <= s.length <= 10^5
    s consists only of lowercase English letters.


"""


class Solution:
    """
    Runtime 721ms Beats 24.80%
    Memory 20.89MB Beats 87.60%
    """

    def resultingString(self, s: str) -> str:
        st = []

        def conseq(a: str, b: str) -> bool:
            return abs(ord(a) - ord(b)) == 1 or (a, b) in [("a", "z"), ("z", "a")]

        for c in s:
            if st and conseq(c, st[-1]):
                st.pop()
            else:
                st.append(c)

        return "".join(st)


class Solution1:
    """
    leetcode solution
    Runtime 440ms Beats 92.56%
    Memory 21.08MB Beats 54.55%
    """

    def resultingString(self, s: str) -> str:
        st = []
        for c in s:
            if st and abs(ord(st[-1]) - ord(c)) in (1, 25):
                st.pop()
            else:
                st.append(c)
        return "".join(st)
